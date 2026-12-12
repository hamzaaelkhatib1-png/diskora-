(() => {
  const lang = localStorage.getItem('deskora-language') || 'en';
  const applyLang = value => {
    document.documentElement.lang = value;
    document.documentElement.dir = value === 'ar' ? 'rtl' : 'ltr';
    localStorage.setItem('deskora-language', value);
    document.querySelectorAll('[data-lang-toggle]').forEach(button => button.classList.toggle('is-ar', value === 'ar'));
  };
  applyLang(lang);
  document.querySelectorAll('[data-lang-toggle]').forEach(button => button.addEventListener('click', () => applyLang(document.documentElement.lang === 'ar' ? 'en' : 'ar')));
  document.querySelectorAll('[data-direction-toggle]').forEach(button => button.addEventListener('click', () => {
    const field = document.querySelector('[data-compose]');
    if (!field) return;
    field.dir = field.dir === 'rtl' ? 'ltr' : 'rtl';
    field.focus();
  }));
  document.querySelectorAll('.compose-tabs input').forEach(input => input.addEventListener('change', () => {
    const field = document.querySelector('[data-compose]');
    const note = input.value === 'note';
    field.placeholder = note ? 'Write an internal note for your team...' : 'Write a reply...';
    field.classList.toggle('note-mode', note);
  }));
  const messages = document.querySelector('#messages');
  if (messages) messages.scrollTop = messages.scrollHeight;
})();
