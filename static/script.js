const loginForm   = document.getElementById('loginForm');
const surveyForm  = document.getElementById('surveyForm');
const resultBlock = document.getElementById('resultBlock');
  
    loginForm.addEventListener('submit', e => {
      e.preventDefault();
      loginForm.classList.add('hidden');
      surveyForm.classList.remove('hidden');
    });
  
    surveyForm.addEventListener('submit', e => {
      e.preventDefault();
  
      const data = {
        name: document.getElementById('name').value.trim(),
        phone: document.getElementById('phone').value.trim(),
        email: document.getElementById('email').value.trim(),
        age: document.getElementById('age').value,
        gender: document.getElementById('gender').value,
        dob: document.getElementById('dob').value,
        favoriteColor: document.getElementById('favoriteColor').value,
        mood: document.getElementById('mood').value,
        subscribe: document.getElementById('subscribe').checked ? 'Да' : 'Нет',
        language: document.querySelector('input[name="language"]:checked').value
      };
  
      document.getElementById('resName').innerText = data.name;
      document.getElementById('resPhone').innerText = data.phone;
      document.getElementById('resEmail').innerText = data.email;
      document.getElementById('resAge').innerText = data.age;
      document.getElementById('resGender').innerText = data.gender;
      document.getElementById('resDob').innerText = data.dob;
      document.getElementById('resColor').innerText = data.favoriteColor;
      document.getElementById('resMood').innerText = data.mood;
      document.getElementById('resSubscribe').innerText = data.subscribe;
      document.getElementById('resLanguage').innerText = data.language;
  
      surveyForm.classList.add('hidden');
      resultBlock.classList.remove('hidden');
    });
  