document.addEventListener('DOMContentLoaded', () => {
    const questionBlocks = document.querySelectorAll('.question-block');
    const submitBtn = document.getElementById('submitBtn');
    const messageDisplay = document.getElementById('message');
    const answers = {};

    questionBlocks.forEach(block => {
        const options = block.querySelectorAll('.option');
        const questionId = block.id;

        options.forEach(option => {
            option.addEventListener('click', () => {
                options.forEach(opt => opt.classList.remove('selected'));
                option.classList.add('selected');
                answers[questionId] = option.dataset.value;
            });
        });
    });

    submitBtn.addEventListener('click', async () => {
        if (Object.keys(answers).length !== questionBlocks.length) {
            messageDisplay.textContent = 'Please answer all questions before submitting.';
            messageDisplay.style.color = 'red';
            return;
        }

        const formattedAnswers = {};
        questionBlocks.forEach((block, index) => {
            const qKey = `Q${index + 1}`;
            formattedAnswers[qKey] = answers[block.id];
        });

        console.log('Answers to send:', formattedAnswers);

       
        try {
            const response = await fetch('http://localhost:5000/submit-survey', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ ANSWERS: formattedAnswers }),
            });

            if (response.ok) {
                messageDisplay.textContent = 'Survey submitted successfully!';
                messageDisplay.style.color = 'green';
                // questionBlocks.forEach(block => {
                //     block.querySelectorAll('.option').forEach(opt => opt.classList.remove('selected'));
                // });
                // submitBtn.disabled = true;
            } else {
                const errorData = await response.json();
                messageDisplay.textContent = `Error submitting survey: ${errorData.message || response.statusText}`;
                messageDisplay.style.color = 'red';
            }
        } catch (error) {
            messageDisplay.textContent = 'Network error or server unreachable.';
            messageDisplay.style.color = 'red';
            console.error('Fetch error:', error);
        }
    });
});