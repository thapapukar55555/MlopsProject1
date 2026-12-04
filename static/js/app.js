(() => {
    const form = document.getElementById('prediction-form');
    const vehicleAge = document.getElementById('Vehicle_Age');
    const underOne = document.getElementById('Vehicle_Age_lt_1_Year');
    const overTwo = document.getElementById('Vehicle_Age_gt_2_Years');
    const button = document.getElementById('predict-button');
    const label = document.getElementById('button-label');
    const feedback = document.getElementById('form-feedback');

    function showValidation() {
        const invalid = [...form.querySelectorAll('input:invalid, select:invalid')];
        form.querySelectorAll('input, select').forEach(field => {
            const isInvalid = !field.validity.valid;
            field.setAttribute('aria-invalid', String(isInvalid));
            field.closest('.field')?.classList.toggle('is-invalid', isInvalid);
        });
        feedback.hidden = invalid.length === 0;
        feedback.textContent = invalid.length
            ? `Please complete or correct ${invalid.length === 1 ? 'this field' : 'these fields'}: ${invalid.map(field => field.labels?.[0]?.textContent.trim() || field.name).join(', ')}.`
            : '';
    }

    form.addEventListener('invalid', showValidation, true);
    form.addEventListener('input', () => {
        if (!feedback.hidden) showValidation();
    });
    form.addEventListener('change', () => {
        if (!feedback.hidden) showValidation();
    });

    function syncVehicleAge() {
        underOne.value = vehicleAge.value === 'under-one' ? '1' : '0';
        overTwo.value = vehicleAge.value === 'over-two' ? '1' : '0';
    }

    vehicleAge.addEventListener('change', syncVehicleAge);
    syncVehicleAge();
    form.addEventListener('submit', () => {
        syncVehicleAge();
        feedback.hidden = true;
        button.disabled = true;
        label.textContent = 'Finding your insight…';
        form.setAttribute('aria-busy', 'true');
    });

    // Restore the button when navigating back to a cached form.
    window.addEventListener('pageshow', () => {
        button.disabled = false;
        label.textContent = 'Get prediction';
        form.removeAttribute('aria-busy');
    });

    const result = document.getElementById('prediction-result');
    if (result) {
        result.focus({ preventScroll: true });
        result.scrollIntoView({ block: 'start' });
    }
})();
