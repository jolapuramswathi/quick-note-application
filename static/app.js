const noteInput = document.getElementById('noteInput');
const saveButton = document.getElementById('saveButton');
const notesList = document.getElementById('notesList');
const emptyState = document.getElementById('emptyState');
const noteCount = document.getElementById('noteCount');
const message = document.getElementById('message');

function formatDate(value) {
  const date = new Date(value);
  return date.toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' });
}

function renderNotes(notes) {
  notesList.replaceChildren();
  noteCount.textContent = notes.length;
  emptyState.hidden = notes.length > 0;

  notes.forEach((note) => {
    const card = document.createElement('article');
    card.className = 'note-card';
    const content = document.createElement('p');
    content.textContent = note.text; // Use textContent so note text is never treated as HTML.
    const date = document.createElement('time');
    date.dateTime = note.created_at;
    date.textContent = formatDate(note.created_at);
    card.append(content, date);
    notesList.append(card);
  });
}

async function loadNotes() {
  try {
    const response = await fetch('/notes');
    if (!response.ok) throw new Error('Could not load notes.');
    renderNotes(await response.json());
  } catch (error) {
    message.textContent = error.message;
  }
}

async function saveNote() {
  const text = noteInput.value;
  message.textContent = '';
  saveButton.disabled = true;
  try {
    const response = await fetch('/notes', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text })
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || 'Could not save note.');
    noteInput.value = '';
    await loadNotes();
    message.style.color = '#26966c';
    message.textContent = 'Note saved successfully.';
  } catch (error) {
    message.style.color = '#d05b62';
    message.textContent = error.message;
  } finally {
    saveButton.disabled = false;
  }
}

saveButton.addEventListener('click', saveNote);
noteInput.addEventListener('keydown', (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') saveNote();
});
loadNotes();
