function showError(inputBox, show) {
    if (show) {
        inputBox.classList.add('error');
    } else {
        inputBox.classList.remove('error');
    }
}

function isValidEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
}

// ----- login -----
const loginForm = document.getElementById('loginForm');
if (loginForm) {
    loginForm.addEventListener('submit', (e) => {
        let valid = true;

        const email = loginForm.querySelector('input[name="email"]');
        const password = loginForm.querySelector('input[name="password"]');

        const emailBox = email.closest('.input-box');
        const passwordBox = password.closest('.input-box');

        if (!isValidEmail(email.value)) {
            showError(emailBox, true);
            valid = false;
        } else {
            showError(emailBox, false);
        }

        if (password.value.length < 6) {
            showError(passwordBox, true);
            valid = false;
        } else {
            showError(passwordBox, false);
        }

        if (!valid) {
            e.preventDefault();
        }
    });
}

// ----- signup -----
const signupForm = document.getElementById('signupForm');
if (signupForm) {
    signupForm.addEventListener('submit', (e) => {
        let valid = true;

        const username = signupForm.querySelector('input[name="username"]');
        const email = signupForm.querySelector('input[name="email"]');
        const password = signupForm.querySelector('#signupPassword');
        const confirmPassword = signupForm.querySelector('#confirmPassword');

        const usernameBox = username.closest('.input-box');
        const emailBox = email.closest('.input-box');
        const passwordBox = password.closest('.input-box');
        const confirmBox = confirmPassword.closest('.input-box');

        if (username.value.trim().length < 2) {
            showError(usernameBox, true);
            valid = false;
        } else {
            showError(usernameBox, false);
        }

        if (!isValidEmail(email.value)) {
            showError(emailBox, true);
            valid = false;
        } else {
            showError(emailBox, false);
        }

        if (password.value.length < 6) {
            showError(passwordBox, true);
            valid = false;
        } else {
            showError(passwordBox, false);
        }

        if (confirmPassword.value !== password.value || confirmPassword.value.length < 6) {
            showError(confirmBox, true);
            valid = false;
        } else {
            showError(confirmBox, false);
        }

        if (!valid) {
            e.preventDefault();
        }
    });
}