// The site is static, so the intake form makes a plain-text summary and hands it
// to the user's mail app. No data leaves the page until they press send.
const form = document.getElementById('intake');

if (form) {
  const result = document.getElementById('result');
  const resultNote = document.getElementById('result-note');
  const resultText = document.getElementById('result-text');
  const mailtoLink = document.getElementById('mailto');
  const copyButton = document.getElementById('copy');

  const FIELDS = [
    ['business', 'Business'],
    ['contact', 'Contact name'],
    ['phone', 'Phone'],
    ['email', 'Email'],
    ['reach', 'Best way to reach you'],
    ['symptom', 'What they see'],
    ['noticed', 'First noticed'],
    ['changed', 'Changed since'],
    ['data', 'Cards or personal data'],
    ['notified', 'Host, Google or processor message'],
    ['platform', 'Platform'],
    ['host', 'Host and plan'],
    ['maintainer', 'Built and maintained by'],
    ['backups', 'Backups'],
    ['dns', 'Registrar and DNS'],
  ];

  function summary() {
    const lines = FIELDS.map(([id, label]) => {
      const value = (document.getElementById(id).value || '').trim();
      return label + ': ' + (value || '(not answered)');
    });
    return lines.join('\n');
  }

  function markInvalid() {
    let first = null;
    form.querySelectorAll('[required]').forEach((el) => {
      const ok = el.value.trim() !== '';
      el.setAttribute('aria-invalid', ok ? 'false' : 'true');
      if (!ok && !first) first = el;
    });
    if (first) first.focus();
    return !first;
  }

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!markInvalid()) return;

    const business = document.getElementById('business').value.trim();
    const body = summary();
    const subject = 'Website job: ' + business;
    const href =
      'mailto:teretz@gmail.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);

    resultText.textContent = body;
    mailtoLink.href = href;
    result.hidden = false;
    resultNote.textContent =
      'If your mail app did not open, copy the answers below and send them to teretz@gmail.com, or call (314) 467-0696.';

    // A long form can be too big for a mail link, so offer the copy every time.
    try {
      window.location.href = href;
    } catch (err) {
      // A blocked mail handler is fine: the copy button is right below.
    }
    result.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  copyButton.addEventListener('click', async () => {
    const text = 'Website job: ' + document.getElementById('business').value.trim() + '\n\n' + summary();
    try {
      await navigator.clipboard.writeText(text);
      copyButton.textContent = 'Copied';
    } catch (err) {
      // Older browsers: select the text so the user can copy it by hand.
      const range = document.createRange();
      range.selectNodeContents(resultText);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      copyButton.textContent = 'Press Ctrl+C';
    }
    setTimeout(() => {
      copyButton.textContent = 'Copy the answers';
    }, 2500);
  });
}
