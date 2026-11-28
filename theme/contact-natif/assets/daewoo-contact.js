/*
 * Daewoo Security - formulaire de contact natif (section daewoo-contact).
 * Reprend le parcours de l'ancienne iframe Lovable : demande -> réponse IA -> transmission.
 * Back-end inchangé : <apiBase>/api/public/contact et /api/public/agent-chat (projet Lovable),
 * pièces jointes dans le stockage Supabase (bucket privé contact-invoices).
 */
(function () {
  'use strict';
  if (window.DaewooContact) return;

  var MAX_FILE = 8 * 1024 * 1024;
  var MAX_PHOTOS = 5;
  var PHOTO_TYPES = ['image/jpeg', 'image/png'];
  var INVOICE_TYPES = ['application/pdf', 'image/jpeg', 'image/png'];
  var PRODUCT_LABEL = { centrale: "Centrale d'alarme", cameras: 'Caméras', accessoires: 'Accessoires' };
  var PURCHASE_LABEL = { us: 'Acheté chez Daewoo Security', reseller: 'Acheté chez un revendeur' };
  var PLACEHOLDER_DEFAULT = 'Décrivez votre demande aussi précisément que possible…';
  var PLACEHOLDER_TECH = 'Décrivez précisément le problème : que se passe-t-il, depuis quand, dans quelles conditions, messages affichés, voyants, etc.';

  function normalizeModel(s) {
    return String(s || '').toUpperCase().replace(/[\s\-_.]/g, '');
  }

  function findCameraModel(models, input) {
    var n = normalizeModel(input);
    if (!n) return null;
    var i;
    for (i = 0; i < models.length; i++) {
      if (normalizeModel(models[i]) === n) return models[i];
    }
    if (n.length < 3) return null;
    for (i = 0; i < models.length; i++) {
      var m = normalizeModel(models[i]);
      if (m.indexOf(n) !== -1 || n.indexOf(m) !== -1) return models[i];
    }
    return null;
  }

  function isOutOfWarranty(dateStr) {
    if (!dateStr) return false;
    var d = new Date(dateStr);
    if (isNaN(d.getTime())) return false;
    var limit = new Date();
    limit.setFullYear(limit.getFullYear() - 2);
    return d.getTime() < limit.getTime();
  }

  function randomId() {
    return Math.random().toString(36).slice(2, 8);
  }

  function safeName(name) {
    return String(name || 'fichier').replace(/[^a-zA-Z0-9._-]+/g, '_').slice(-120);
  }

  function todayIso() {
    var d = new Date();
    var m = String(d.getMonth() + 1).padStart(2, '0');
    var day = String(d.getDate()).padStart(2, '0');
    return d.getFullYear() + '-' + m + '-' + day;
  }

  function show(el, visible) {
    if (el) el.hidden = !visible;
  }

  function setBusy(btn, busy) {
    if (!btn) return;
    btn.disabled = busy;
    btn.setAttribute('aria-busy', busy ? 'true' : 'false');
    var idle = btn.querySelector('[data-dwc-idle]');
    var wait = btn.querySelector('[data-dwc-busy]');
    if (idle) idle.hidden = busy;
    if (wait) wait.hidden = !busy;
  }

  function init(root) {
    if (!root || root.__dwcReady) return;
    var host = root.closest('.shopify-section') || root.parentNode || document;
    var cfgEl = host.querySelector('[data-dwc-config]');
    if (!cfgEl) return;
    var cfg;
    try {
      cfg = JSON.parse(cfgEl.textContent);
    } catch (e) {
      return;
    }
    root.__dwcReady = true;

    var apiBase = String(cfg.apiBase || '').replace(/\/+$/, '');
    var cameraModels = String(cfg.cameraModels || '')
      .split(/[\s,;]+/)
      .map(function (s) { return s.trim(); })
      .filter(Boolean);
    var centrales = Array.isArray(cfg.centrales) ? cfg.centrales : [];
    var headings = cfg.headings || {};
    var reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function q(sel) { return root.querySelector(sel); }
    function qa(sel) { return Array.prototype.slice.call(root.querySelectorAll(sel)); }

    var form = q('[data-dwc-form]');
    var panel = q('[data-dwc-panel]');
    var kicker = q('[data-dwc-kicker]');
    var heading = q('[data-dwc-heading]');
    var steps = qa('[data-dwc-step]');
    var announcer = q('[data-dwc-announcer]');

    var techPanel = q('[data-dwc-tech]');
    var commercialTip = q('[data-dwc-commercial]');
    var usBox = q('[data-dwc-us]');
    var resellerBox = q('[data-dwc-reseller]');
    var warranty = q('[data-dwc-warranty]');
    var centraleBox = q('[data-dwc-centrale]');
    var centralePick = q('[data-dwc-centrale-pick]');
    var centraleChosen = q('[data-dwc-centrale-chosen]');
    var centraleName = q('[data-dwc-centrale-name]');
    var manualLink = q('[data-dwc-manual]');
    var manualText = q('[data-dwc-manual-text]');
    var cameraBox = q('[data-dwc-camera]');
    var cameraOk = q('[data-dwc-camera-ok]');
    var cameraKo = q('[data-dwc-camera-ko]');
    var cameraMatch = q('[data-dwc-camera-match]');
    var msgHint = q('[data-dwc-msg-hint]');

    var invoiceInput = q('[data-dwc-invoice-input]');
    var invoiceBtn = q('[data-dwc-invoice-btn]');
    var invoiceRow = q('[data-dwc-invoice-row]');
    var invoiceName = q('[data-dwc-invoice-name]');

    var photosInput = q('[data-dwc-photos-input]');
    var photosBtn = q('[data-dwc-photos-btn]');
    var photosBtnText = q('[data-dwc-photos-btn-text]');
    var photosList = q('[data-dwc-photos-list]');
    var tplPhoto = q('[data-dwc-tpl-photo]');
    var tplWait = q('[data-dwc-tpl-wait]');

    var waCheck = q('[data-dwc-wa-check]');
    var waBox = q('[data-dwc-wa-box]');

    var errorBox = q('[data-dwc-error]');
    var errorText = q('[data-dwc-error-text]');
    var submitBtn = q('[data-dwc-submit]');

    var answerPanel = q('[data-dwc-answer]');
    var aiText = q('[data-dwc-ai]');
    var aiFallback = q('[data-dwc-ai-fallback]');
    var nextDefault = q('[data-dwc-next-default]');
    var nextTech = q('[data-dwc-next-tech]');
    var offer = q('[data-dwc-offer]');
    var chatBox = q('[data-dwc-chat]');
    var chatLog = q('[data-dwc-chat-log]');
    var chatForm = q('[data-dwc-chat-form]');
    var chatInput = q('[data-dwc-chat-input]');
    var chatSend = q('[data-dwc-chat-send]');
    var sendError = q('[data-dwc-send-error]');
    var sendErrorText = q('[data-dwc-send-error-text]');
    var sendBtn = q('[data-dwc-send]');
    var editBtn = q('[data-dwc-edit]');
    var resolvedBtn = q('[data-dwc-resolved]');

    var donePanel = q('[data-dwc-done]');
    var recapMeta = q('[data-dwc-recap-meta]');
    var recapMsg = q('[data-dwc-recap-msg]');
    var recapWa = q('[data-dwc-recap-wa]');

    if (!form || !submitBtn) return;

    var state = {
      phase: 'form',
      aiAnswer: null,
      invoice: null,
      photos: [],
      uploading: 0,
      chat: null
    };

    var dateInput = form.querySelector('[name="purchaseDate"]');
    if (dateInput) dateInput.max = todayIso();

    /* ---------- Lecture du formulaire ---------- */
    function field(name) {
      return form.querySelector('[name="' + name + '"]');
    }
    function text(name) {
      var el = field(name);
      return el ? String(el.value || '') : '';
    }
    function radio(name) {
      var el = form.querySelector('input[name="' + name + '"]:checked');
      return el ? el.value : '';
    }
    function uncheck(name) {
      qa('input[name="' + name + '"]').forEach(function (el) { el.checked = false; });
    }
    function findCentrale(id) {
      for (var i = 0; i < centrales.length; i++) {
        if (centrales[i].id === id) return centrales[i];
      }
      return null;
    }
    function recipient() {
      return radio('inquiryType') === 'technique' ? cfg.supportEmail : cfg.salesEmail;
    }

    function announce(message) {
      if (!announcer) return;
      announcer.textContent = '';
      window.requestAnimationFrame(function () { announcer.textContent = message; });
    }

    function outOfWarranty() {
      return radio('inquiryType') === 'technique' && radio('purchasedFrom') === 'us' && isOutOfWarranty(text('purchaseDate'));
    }

    function buildTechnicalDetails() {
      if (radio('inquiryType') !== 'technique') return null;
      var from = radio('purchasedFrom');
      var product = radio('product');
      if (!from || !product) return null;
      var cam = text('cameraModel').trim();
      var matched = product === 'cameras' ? findCameraModel(cameraModels, cam) : null;
      var details = {
        purchasedFrom: from,
        product: product,
        outOfWarranty: outOfWarranty()
      };
      if (from === 'us') {
        details.orderNumber = text('orderNumber').trim();
        details.purchaseDate = text('purchaseDate');
      }
      if (product === 'centrale' && radio('centraleModel')) details.centraleModel = radio('centraleModel');
      if (product === 'cameras') {
        details.cameraModel = matched || cam;
        details.cameraModelKnown = Boolean(matched);
      }
      if (from === 'reseller' && state.invoice) {
        details.invoicePath = state.invoice.path;
        details.invoiceFilename = state.invoice.filename;
      }
      return details;
    }

    function buildAgentSummary(details) {
      var lines = ['Contexte client — demande technique Daewoo Security'];
      if (details) {
        lines.push('Provenance : ' + PURCHASE_LABEL[details.purchasedFrom]);
        if (details.purchasedFrom === 'us') {
          if (details.orderNumber) lines.push('Commande : ' + details.orderNumber);
          if (details.purchaseDate) lines.push("Date d'achat : " + details.purchaseDate);
          lines.push(details.outOfWarranty
            ? 'Garantie : HORS GARANTIE (achat > 2 ans, pas de prise en charge matérielle)'
            : 'Garantie : potentiellement sous garantie (< 2 ans)');
        } else {
          lines.push('Garantie : gérée par le revendeur');
        }
        lines.push('Produit : ' + PRODUCT_LABEL[details.product]);
        if (details.product === 'centrale' && details.centraleModel) {
          lines.push('Modèle de centrale : ' + details.centraleModel);
          var c = findCentrale(details.centraleModel);
          if (c && c.manualUrl) lines.push('Manuel PDF : ' + details.centraleModel + ' (manuel complet disponible)');
        }
        if (details.product === 'cameras' && details.cameraModel) {
          lines.push('Modèle de caméra : ' + details.cameraModel + (details.cameraModelKnown === false ? ' (référence non reconnue)' : ''));
        }
      }
      lines.push('');
      lines.push('Panne / question décrite par le client :');
      lines.push(text('message').trim());
      if (state.aiAnswer) {
        lines.push('');
        lines.push("Première réponse déjà donnée par l'assistant :");
        lines.push(state.aiAnswer.trim());
      }
      return lines.join('\n');
    }

    /* ---------- Affichage conditionnel ---------- */
    function update() {
      var type = radio('inquiryType');
      var tech = type === 'technique';
      var from = radio('purchasedFrom');
      var product = radio('product');

      show(techPanel, tech);
      show(commercialTip, type === 'commercial');
      show(usBox, tech && from === 'us');
      show(resellerBox, tech && from === 'reseller');
      show(warranty, outOfWarranty());
      show(centraleBox, tech && product === 'centrale');
      show(cameraBox, tech && product === 'cameras');

      var chosen = radio('centraleModel');
      show(centralePick, !chosen);
      show(centraleChosen, Boolean(chosen));
      if (chosen && centraleName) {
        centraleName.textContent = chosen;
        var c = findCentrale(chosen);
        if (manualLink) {
          var hasManual = Boolean(c && c.manualUrl);
          show(manualLink, hasManual);
          if (hasManual) {
            manualLink.href = c.manualUrl;
            manualText.textContent = 'Télécharger le manuel complet de la ' + chosen;
          }
        }
      }

      var cam = text('cameraModel').trim();
      var match = cam ? findCameraModel(cameraModels, cam) : null;
      show(cameraOk, Boolean(cam && match));
      show(cameraKo, Boolean(cam && !match));
      if (match && cameraMatch) cameraMatch.textContent = match;

      var message = field('message');
      if (message) message.placeholder = tech ? PLACEHOLDER_TECH : PLACEHOLDER_DEFAULT;
      show(msgHint, tech);

      show(waBox, Boolean(waCheck && waCheck.checked));

      show(invoiceBtn, !state.invoice);
      show(invoiceRow, Boolean(state.invoice));
      if (state.invoice && invoiceName) invoiceName.textContent = state.invoice.filename;

      show(photosBtn, state.photos.length < MAX_PHOTOS);
      if (photosBtnText) photosBtnText.textContent = state.photos.length ? "Ajouter d'autres photos" : 'Joindre des photos';
    }

    function renderPhotos() {
      if (!photosList || !tplPhoto) return;
      photosList.innerHTML = '';
      state.photos.forEach(function (p) {
        var li = tplPhoto.content.firstElementChild.cloneNode(true);
        li.querySelector('[data-name]').textContent = p.filename;
        var btn = li.querySelector('[data-remove]');
        btn.setAttribute('aria-label', 'Retirer la photo ' + p.filename);
        btn.addEventListener('click', function () {
          state.photos = state.photos.filter(function (x) { return x.path !== p.path; });
          renderPhotos();
          update();
          announce('Photo retirée : ' + p.filename);
          if (photosBtn && !photosBtn.hidden) photosBtn.focus();
        });
        photosList.appendChild(li);
      });
      show(photosList, state.photos.length > 0);
    }

    /* ---------- Erreurs ---------- */
    function clearInvalid() {
      qa('[aria-invalid="true"]').forEach(function (el) { el.removeAttribute('aria-invalid'); });
    }
    function hideError() {
      show(errorBox, false);
      clearInvalid();
    }
    function showError(message, el) {
      clearInvalid();
      if (errorText) errorText.textContent = message;
      show(errorBox, true);
      if (el) {
        if (el.classList && el.classList.contains('dwc-input')) el.setAttribute('aria-invalid', 'true');
        try { el.focus({ preventScroll: true }); } catch (e) { el.focus(); }
        var target = el.closest('fieldset, .dwc-field, [data-dwc-reseller]') || el;
        target.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'center' });
      }
    }

    function validate() {
      var name = field('name');
      var email = field('email');
      var message = field('message');
      if (!text('name').trim()) return { msg: "Merci d'indiquer votre nom.", el: name };
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(text('email').trim())) {
        return { msg: 'Merci d\'indiquer une adresse email valide (ex. vous@exemple.fr).', el: email };
      }
      if (radio('inquiryType') === 'technique') {
        var from = radio('purchasedFrom');
        if (!from) return { msg: 'Indiquez où le produit a été acheté.', el: form.querySelector('input[name="purchasedFrom"]') };
        if (from === 'us') {
          if (!text('orderNumber').trim()) return { msg: "Merci d'indiquer le numéro de commande.", el: field('orderNumber') };
          if (!text('purchaseDate')) return { msg: "Merci d'indiquer la date d'achat.", el: field('purchaseDate') };
        }
        if (from === 'reseller' && !state.invoice) {
          return { msg: 'Merci de joindre une copie de votre facture du revendeur (PDF ou image).', el: invoiceBtn };
        }
        var product = radio('product');
        if (!product) return { msg: 'Sélectionnez le produit concerné.', el: form.querySelector('input[name="product"]') };
        if (product === 'centrale' && !radio('centraleModel')) {
          return { msg: 'Sélectionnez le modèle de centrale concerné.', el: form.querySelector('input[name="centraleModel"]') };
        }
        if (product === 'cameras') {
          var cam = text('cameraModel').trim();
          if (!cam) return { msg: 'Indiquez le modèle exact de votre caméra (ex. W503, IP506P).', el: field('cameraModel') };
          if (!findCameraModel(cameraModels, cam)) {
            return { msg: "Ce modèle de caméra n'est pas reconnu dans notre catalogue. Vérifiez la référence (ex. W503, W512, EP506, IP506P, IPC504M).", el: field('cameraModel') };
          }
        }
      }
      if (text('message').trim().length < 5) return { msg: 'Votre message doit contenir au moins 5 caractères.', el: message };
      if (state.uploading > 0) return { msg: 'Merci de patienter pendant le téléversement des fichiers.', el: null };
      return null;
    }

    /* ---------- Appels réseau ---------- */
    function api(path, body) {
      return fetch(apiBase + path, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body)
      }).then(function (res) {
        return res.json().catch(function () { return {}; }).then(function (data) {
          return { ok: res.ok, status: res.status, data: data || {} };
        });
      });
    }

    function uploadFile(file, path) {
      if (!cfg.uploadUrl || !cfg.uploadKey) return Promise.reject(new Error('config'));
      var url = String(cfg.uploadUrl).replace(/\/+$/, '') + '/storage/v1/object/' + cfg.uploadBucket + '/' +
        path.split('/').map(encodeURIComponent).join('/');
      return fetch(url, {
        method: 'POST',
        headers: {
          apikey: cfg.uploadKey,
          Authorization: 'Bearer ' + cfg.uploadKey,
          'Content-Type': file.type || 'application/octet-stream',
          'x-upsert': 'false'
        },
        body: file
      }).then(function (res) {
        if (!res.ok) throw new Error('upload ' + res.status);
        return path;
      });
    }

    /* ---------- Étapes ---------- */
    function setStep(n, moveFocus) {
      steps.forEach(function (li) {
        var k = Number(li.getAttribute('data-dwc-step'));
        li.classList.toggle('is-active', k === n);
        li.classList.toggle('is-done', k < n);
        if (k === n) li.setAttribute('aria-current', 'step');
        else li.removeAttribute('aria-current');
      });
      if (kicker) kicker.textContent = 'Étape ' + n + ' sur 3';
      if (heading && headings[n]) heading.textContent = headings[n];
      if (moveFocus && heading) {
        try { heading.focus({ preventScroll: true }); } catch (e) { heading.focus(); }
        var top = panel.getBoundingClientRect().top;
        if (top < 0 || top > window.innerHeight * 0.4) {
          panel.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'start' });
        }
      }
    }

    function showPhase(phase) {
      state.phase = phase;
      show(form, phase === 'form' || phase === 'answering');
      show(answerPanel, phase === 'answered' || phase === 'sending');
      show(donePanel, phase === 'done');
    }

    function fillRecipient() {
      var r = recipient();
      qa('[data-dwc-recipient]').forEach(function (el) { el.textContent = r; });
    }

    function resetChat() {
      state.chat = null;
      if (chatLog) chatLog.innerHTML = '';
      show(chatBox, false);
    }

    function showAnswer() {
      var tech = radio('inquiryType') === 'technique';
      if (aiText) aiText.textContent = state.aiAnswer || '';
      show(aiText, Boolean(state.aiAnswer));
      show(aiFallback, !state.aiAnswer);
      show(nextDefault, !tech);
      show(nextTech, tech);
      fillRecipient();
      resetChat();
      show(offer, tech);
      show(sendError, false);
      showPhase('answered');
      setStep(2, true);
    }

    function showDone() {
      var type = radio('inquiryType');
      var typeLabel = type === 'technique' ? 'Demande technique' : type === 'commercial' ? 'Demande commerciale' : 'Demande';
      var meta = typeLabel;
      var count = state.photos.length;
      if (count) meta += ' · ' + count + ' photo' + (count > 1 ? 's' : '') + ' jointe' + (count > 1 ? 's' : '');
      var video = Boolean(waCheck && waCheck.checked);
      if (video) meta += ' · vidéo annoncée via WhatsApp';
      if (recapMeta) recapMeta.textContent = meta;
      var msg = text('message').trim();
      if (recapMsg) recapMsg.textContent = msg ? '« ' + msg.slice(0, 220) + (msg.length > 220 ? '…' : '') + ' »' : '';
      show(recapWa, video);
      fillRecipient();
      showPhase('done');
      setStep(3, true);
    }

    function resetAll() {
      form.reset();
      state.aiAnswer = null;
      state.invoice = null;
      state.photos = [];
      resetChat();
      renderPhotos();
      hideError();
      show(sendError, false);
      update();
      showPhase('form');
      setStep(1, true);
    }

    /* ---------- Étape 1 : envoi de la question ---------- */
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (state.phase === 'answering') return;
      hideError();

      if (text('website')) {
        // Champ piège rempli : robot probable, on n'envoie rien.
        showDone();
        return;
      }

      var problem = validate();
      if (problem) {
        showError(problem.msg, problem.el);
        return;
      }

      state.phase = 'answering';
      setBusy(submitBtn, true);
      form.setAttribute('aria-busy', 'true');
      announce('Analyse de votre demande en cours…');

      api('/api/public/contact', {
        action: 'answer',
        message: text('message'),
        inquiryType: radio('inquiryType'),
        technicalDetails: buildTechnicalDetails()
      })
        .then(function (res) {
          var answer = res.ok && res.data ? res.data.answer : null;
          state.aiAnswer = typeof answer === 'string' && answer.trim() ? answer.trim() : null;
        })
        .catch(function () {
          state.aiAnswer = null;
        })
        .then(function () {
          setBusy(submitBtn, false);
          form.removeAttribute('aria-busy');
          showAnswer();
        });
    });

    form.addEventListener('change', function (event) {
      var t = event.target;
      if (t.name === 'inquiryType' && t.value !== 'technique') {
        uncheck('purchasedFrom');
        uncheck('product');
        uncheck('centraleModel');
        ['orderNumber', 'purchaseDate', 'cameraModel'].forEach(function (n) { if (field(n)) field(n).value = ''; });
        state.invoice = null;
      }
      if (t.name === 'product') {
        if (t.value !== 'centrale') uncheck('centraleModel');
        if (t.value !== 'cameras' && field('cameraModel')) field('cameraModel').value = '';
      }
      if (t.name === 'centraleModel' && t.checked) {
        update();
        var clear = q('[data-dwc-centrale-clear]');
        if (clear) clear.focus();
        announce('Centrale sélectionnée : ' + t.value);
        return;
      }
      update();
    });

    form.addEventListener('input', function (event) {
      if (event.target.getAttribute('aria-invalid') === 'true') event.target.removeAttribute('aria-invalid');
      if (event.target.name === 'cameraModel' || event.target.name === 'purchaseDate') update();
    });

    var centraleClear = q('[data-dwc-centrale-clear]');
    if (centraleClear) {
      centraleClear.addEventListener('click', function () {
        uncheck('centraleModel');
        update();
        var first = form.querySelector('input[name="centraleModel"]');
        if (first) first.focus();
      });
    }

    /* ---------- Facture ---------- */
    if (invoiceBtn && invoiceInput) {
      invoiceBtn.addEventListener('click', function () { invoiceInput.click(); });
      invoiceInput.addEventListener('change', function () {
        var file = invoiceInput.files && invoiceInput.files[0];
        invoiceInput.value = '';
        if (!file) return;
        hideError();
        if (file.size > MAX_FILE) {
          showError('Le fichier dépasse 8 Mo. Compressez-le ou envoyez un PDF plus léger.', invoiceBtn);
          return;
        }
        if (file.type && INVOICE_TYPES.indexOf(file.type) === -1) {
          showError('Format non accepté : envoyez la facture en PDF, JPG ou PNG.', invoiceBtn);
          return;
        }
        var path = Date.now() + '-' + randomId() + '-' + safeName(file.name);
        state.uploading++;
        setBusy(invoiceBtn, true);
        uploadFile(file, path)
          .then(function () {
            state.invoice = { path: path, filename: file.name };
            announce('Facture jointe : ' + file.name);
          })
          .catch(function () {
            showError('Le téléversement de la facture a échoué. Réessayez.', invoiceBtn);
          })
          .then(function () {
            state.uploading--;
            setBusy(invoiceBtn, false);
            update();
            var clear = q('[data-dwc-invoice-clear]');
            if (state.invoice && clear) clear.focus();
          });
      });
      var invoiceClear = q('[data-dwc-invoice-clear]');
      if (invoiceClear) {
        invoiceClear.addEventListener('click', function () {
          state.invoice = null;
          update();
          invoiceBtn.focus();
        });
      }
    }

    /* ---------- Photos ---------- */
    if (photosBtn && photosInput) {
      photosBtn.addEventListener('click', function () { photosInput.click(); });
      photosInput.addEventListener('change', function () {
        var files = Array.prototype.slice.call(photosInput.files || []);
        photosInput.value = '';
        if (!files.length) return;
        hideError();
        var remaining = MAX_PHOTOS - state.photos.length;
        if (remaining <= 0) {
          showError('Vous pouvez joindre jusqu\'à ' + MAX_PHOTOS + ' photos.', photosBtn);
          return;
        }
        if (files.length > remaining) {
          showError('Seules les ' + remaining + ' premières photos seront jointes (5 au maximum).', null);
          files = files.slice(0, remaining);
        }
        state.uploading++;
        setBusy(photosBtn, true);
        var chain = Promise.resolve();
        files.forEach(function (file) {
          chain = chain.then(function () {
            if (file.size > MAX_FILE) {
              showError('« ' + file.name + ' » dépasse 8 Mo : compressez-la avant de l\'envoyer.', null);
              return;
            }
            if (PHOTO_TYPES.indexOf(file.type) === -1) {
              showError('« ' + file.name + ' » n\'est pas au format JPG ou PNG.', null);
              return;
            }
            var path = 'photos/' + Date.now() + '-' + randomId() + '-' + safeName(file.name);
            return uploadFile(file, path)
              .then(function () {
                state.photos.push({ path: path, filename: file.name });
                renderPhotos();
                announce('Photo ajoutée : ' + file.name);
              })
              .catch(function () {
                showError('Le téléversement de « ' + file.name + ' » a échoué.', null);
              });
          });
        });
        chain.then(function () {
          state.uploading--;
          setBusy(photosBtn, false);
          update();
        });
      });
    }

    if (waCheck) waCheck.addEventListener('change', update);

    /* ---------- Étape 2 : actions ---------- */
    if (editBtn) {
      editBtn.addEventListener('click', function () {
        showPhase('form');
        setStep(1, true);
      });
    }

    if (resolvedBtn) {
      resolvedBtn.addEventListener('click', function () {
        if (window.confirm('Votre problème est résolu ? Le formulaire va être vidé.')) resetAll();
      });
    }

    if (sendBtn) {
      sendBtn.addEventListener('click', function () {
        if (state.phase === 'sending') return;
        show(sendError, false);
        state.phase = 'sending';
        setBusy(sendBtn, true);
        if (editBtn) editBtn.disabled = true;
        if (resolvedBtn) resolvedBtn.disabled = true;
        api('/api/public/contact', {
          name: text('name').trim(),
          email: text('email').trim(),
          phone: text('phone').trim(),
          inquiryType: radio('inquiryType'),
          message: text('message'),
          aiAnswer: state.aiAnswer,
          technicalDetails: buildTechnicalDetails(),
          photos: state.photos.map(function (p) { return { path: p.path, filename: p.filename }; }),
          sendsVideoViaWhatsapp: Boolean(waCheck && waCheck.checked)
        })
          .then(function (res) {
            if (res.ok && res.data && res.data.ok) {
              showDone();
              return;
            }
            throw new Error((res.data && res.data.error) || "L'envoi a échoué.");
          })
          .catch(function (err) {
            state.phase = 'answered';
            var message = err && err.message && err.message !== 'Failed to fetch' && err.name !== 'TypeError'
              ? err.message
              : "Impossible d'envoyer le message pour le moment. Vérifiez votre connexion ou écrivez-nous à " + recipient() + '.';
            if (sendErrorText) sendErrorText.textContent = message;
            show(sendError, true);
          })
          .then(function () {
            setBusy(sendBtn, false);
            if (editBtn) editBtn.disabled = false;
            if (resolvedBtn) resolvedBtn.disabled = false;
          });
      });
    }

    var resetBtn = q('[data-dwc-reset]');
    if (resetBtn) resetBtn.addEventListener('click', resetAll);

    /* ---------- Agent technique ---------- */
    function chatNode(cls, who, content) {
      var div = document.createElement('div');
      div.className = 'dwc-msg ' + cls;
      if (who) {
        var span = document.createElement('span');
        span.className = 'dwc-msg__who';
        span.textContent = who;
        div.appendChild(span);
      }
      div.appendChild(document.createTextNode(content));
      return div;
    }

    function scrollChat() {
      if (chatLog) chatLog.scrollTop = chatLog.scrollHeight;
    }

    function appendMessage(m, index) {
      if (!chatLog) return;
      var node = index === 0 && m.role === 'user'
        ? chatNode('dwc-msg--ctx', '', "✓ Contexte de votre demande transmis automatiquement à l'agent.")
        : chatNode(m.role === 'user' ? 'dwc-msg--user' : 'dwc-msg--bot', m.role === 'user' ? 'Vous' : 'Agent Daewoo', m.content);
      chatLog.appendChild(node);
      scrollChat();
    }

    function setChatLoading(loading) {
      if (!state.chat) return;
      state.chat.loading = loading;
      if (state.chat.waitNode) {
        state.chat.waitNode.remove();
        state.chat.waitNode = null;
      }
      if (loading && tplWait) {
        state.chat.waitNode = tplWait.content.firstElementChild.cloneNode(true);
        chatLog.appendChild(state.chat.waitNode);
        scrollChat();
      }
      if (chatSend) chatSend.disabled = loading;
      if (chatInput) chatInput.disabled = loading;
      if (!loading && chatInput) chatInput.focus();
    }

    function sendChat() {
      var chat = state.chat;
      if (!chat) return;
      var history = chat.messages;
      if (history.length > 40) history = [history[0]].concat(history.slice(-39));
      setChatLoading(true);
      api('/api/public/agent-chat', { messages: history, conversationId: chat.conversationId })
        .then(function (res) {
          if (state.chat !== chat) return;
          if (res.ok && res.data && res.data.text) {
            var reply = { role: 'assistant', content: String(res.data.text) };
            chat.messages.push(reply);
            appendMessage(reply, chat.messages.length - 1);
          } else {
            throw new Error((res.data && res.data.error) || "L'agent est momentanément indisponible.");
          }
        })
        .catch(function (err) {
          if (state.chat !== chat) return;
          var msg = err && err.message && err.name !== 'TypeError' ? err.message : "Impossible de joindre l'agent.";
          chatLog.appendChild(chatNode('dwc-msg--err', '', msg));
          scrollChat();
        })
        .then(function () {
          if (state.chat === chat) setChatLoading(false);
        });
    }

    var chatOpen = q('[data-dwc-chat-open]');
    if (chatOpen) {
      chatOpen.addEventListener('click', function () {
        var opener = {
          role: 'user',
          content: (buildAgentSummary(buildTechnicalDetails()) + "\n\nMerci de m'aider à résoudre ce problème.").slice(0, 7900)
        };
        state.chat = {
          messages: [opener],
          conversationId: 'daewoo-' + Date.now() + '-' + randomId(),
          loading: false,
          waitNode: null
        };
        chatLog.innerHTML = '';
        show(offer, false);
        show(chatBox, true);
        appendMessage(opener, 0);
        sendChat();
      });
    }

    if (chatForm) {
      chatForm.addEventListener('submit', function (event) {
        event.preventDefault();
        if (!state.chat || state.chat.loading) return;
        var value = (chatInput.value || '').trim().slice(0, 2000);
        if (!value) return;
        var m = { role: 'user', content: value };
        state.chat.messages.push(m);
        appendMessage(m, state.chat.messages.length - 1);
        chatInput.value = '';
        sendChat();
      });
    }

    renderPhotos();
    update();
  }

  function initAll(scope) {
    Array.prototype.forEach.call((scope || document).querySelectorAll('[data-dwc]'), init);
  }

  window.DaewooContact = { init: init, initAll: initAll };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { initAll(document); });
  } else {
    initAll(document);
  }
  document.addEventListener('shopify:section:load', function (event) { initAll(event.target); });
})();
