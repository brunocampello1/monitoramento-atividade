document.addEventListener('DOMContentLoaded', () => {
    applySavedTheme();

    document.querySelectorAll('.habit-toggle').forEach(button => {
        button.addEventListener('click', handleHabitToggle);
    });

    document.querySelectorAll('.subtask-toggle-btn').forEach(button => {
        button.addEventListener('click', handleSubtaskToggle);
    });

    const themeToggle = document.getElementById('themeToggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const current = document.documentElement.getAttribute('data-theme') || 'light';
            applyTheme(current === 'dark' ? 'light' : 'dark');
        });
    }
});

function applySavedTheme() {
    const savedTheme = localStorage.getItem('theme') || 'light';
    applyTheme(savedTheme);
}

function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);

    const toggle = document.getElementById('themeToggle');
    if (!toggle) return;

    if (theme === 'dark') {
        toggle.innerHTML = '<i class="ph ph-sun"></i><span>Modo claro</span>';
    } else {
        toggle.innerHTML = '<i class="ph ph-moon"></i><span>Modo escuro</span>';
    }
}

async function handleHabitToggle(event) {
    const button = event.currentTarget;
    const habitoId = button.dataset.habito;
    const data = button.dataset.data;

    if (!habitoId || !data) {
        return;
    }

    button.disabled = true;
    try {
        const response = await fetch(`/toggle_habito/${habitoId}/${data}`, {
            method: 'POST',
            headers: {
                'X-Requested-With': 'XMLHttpRequest'
            }
        });

        if (!response.ok) {
            throw new Error('Falha ao atualizar hábito');
        }

        const result = await response.json();
        const icon = button.querySelector('i');

        if (result.concluido) {
            button.classList.add('active');
            if (icon) icon.className = 'ph-fill ph-check-circle';
        } else {
            button.classList.remove('active');
            if (icon) icon.className = 'ph ph-circle';
        }
    } catch (error) {
        console.error(error);
    } finally {
        button.disabled = false;
    }
}

async function handleSubtaskToggle(event) {
    const button = event.currentTarget;
    const subtarefaId = button.dataset.subtarefa;

    if (!subtarefaId) {
        return;
    }

    button.disabled = true;
    try {
        const response = await fetch(`/toggle_subtarefa/${subtarefaId}`, {
            method: 'POST',
            headers: {
                'X-Requested-With': 'XMLHttpRequest'
            }
        });

        if (!response.ok) {
            throw new Error('Falha ao atualizar subtarefa');
        }

        const result = await response.json();
        const icon = button.querySelector('i');
        const item = button.closest('.subtask-item');
        const card = button.closest('.card');
        const progressBar = card?.querySelector('.progress-bar');
        const progressText = card?.querySelector('.progress-text');

        if (result.concluida) {
            button.classList.add('active');
            if (icon) icon.className = 'ph-fill ph-check-circle';
            if (item) item.querySelector('span')?.classList.add('strikethrough');
        } else {
            button.classList.remove('active');
            if (icon) icon.className = 'ph ph-circle';
            if (item) item.querySelector('span')?.classList.remove('strikethrough');
        }

        if (progressBar) {
            progressBar.style.width = `${result.progresso}%`;
        }
        if (progressText) {
            progressText.textContent = `${result.progresso}% Concluído`;
        }
    } catch (error) {
        console.error(error);
    } finally {
        button.disabled = false;
    }
}
