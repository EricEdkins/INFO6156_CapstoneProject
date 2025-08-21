// Generate sample dates for records
function generateSampleDates() {
  const dates = [];
  const today = new Date();
  for (let i = 0; i < 30; i++) {
    const date = new Date();
    date.setDate(today.getDate() - i);
    dates.push(date.toISOString().split('T')[0]);
  }
  return dates;
}

let cameras = JSON.parse(localStorage.getItem('userCameras')) || [];
console.log('Cameras loaded from localStorage:', cameras);
const grid = document.getElementById('cameraGrid');

function renderCameras() {
  // Clear existing cameras
  grid.innerHTML = '';

  // Render all cameras
  cameras.forEach(cam => {

    if (cam.sourcetype == 1) {

      const card = document.createElement('div');
      card.className = 'card';
      // Generate random time in hh:mm:ss format


      card.innerHTML = `
        <div class="image-container">
          ${cam.url
          ? `<div class="video-wrapper" style="height: 230px; overflow: hidden">
                <iframe width="100%" height="120%" src="${cam.url}" frameborder="0" allow="autoplay; fullscreen" allowfullscreen style="transform: scale(1.2); transform-origin: center"></iframe>
              </div>`
          : `<img src="${cam.img}" alt="${cam.name}">`
        }
        </div>
        <div class="card-content">
          <div class="card-title">${cam.name}</div>
          <div>${cam.location}</div>
          <div class="status">${cam.status}</div>
          <button class="delete-btn" data-id="${cam.id}">
            <svg viewBox="0 0 24 24" width="16" height="16">
              <path fill="currentColor" d="M19,4H15.5L14.5,3H9.5L8.5,4H5V6H19M6,19A2,2 0 0,0 8,21H16A2,2 0 0,0 18,19V7H6V19Z"/>
            </svg>
          </button>
        </div>
      `;
      grid.appendChild(card);

      // Add delete button handler
      const deleteBtn = card.querySelector('.delete-btn');
      deleteBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        const cameraId = parseInt(deleteBtn.dataset.id);
        showDeleteModal(cameraId);
      });

    } else {
      return; // Skip rendering for sourcetype other than 1
    }
  });
}

// Initial render
if (cameras.length === 0) {
  console.warn('No cameras found in localStorage');
} else {
  console.log('Cameras loaded from localStorage----> Diego:', cameras);
}
renderCameras();

// Listen for camera updates
window.addEventListener('camerasUpdated', () => {
  cameras = JSON.parse(localStorage.getItem('userCameras')) || [];
  renderCameras();
});

const panel = document.getElementById('sidePanel');
const panelTitle = document.getElementById('panelTitle');

// cameras.forEach(cam => {
//   const card = document.createElement('div');
//   card.className = 'card';
//   // Generate random time in hh:mm:ss format
//   const randomTime = () => {
//     const pad = n => n.toString().padStart(2, '0');
//     const hours = pad(Math.floor(Math.random() * 24));
//     const mins = pad(Math.floor(Math.random() * 60));
//     const secs = pad(Math.floor(Math.random() * 60));
//     return `${hours}:${mins}:${secs}`;
//   };

//   card.innerHTML = `
//     <div class="image-container">
//       ${cam.url
//       ? `<div class="video-wrapper" style="height: 230px; overflow: hidden">
//             <iframe width="100%" height="120%" src="${cam.url}" frameborder="0" allow="autoplay; fullscreen" allowfullscreen style="transform: scale(1.2); transform-origin: center"></iframe>
//           </div>`
//       : `<img src="${cam.img}" alt="${cam.name}">`
//     }
//     </div>
//     <div class="card-content">
//       <div class="card-title">${cam.name}</div>
//       <div>${cam.location}</div>
//       <div class="status">${cam.status}</div>
//     </div>
//   `;
//   grid.appendChild(card);
// });


let isPanelOpen = false;

function togglePanel() {
  isPanelOpen = !isPanelOpen;
  if (isPanelOpen) {
    panel.classList.add('open');
  } else {
    panel.classList.remove('open');
  }
}

function openPanel(name) {
  panelTitle.textContent = name;
  if (!isPanelOpen) {
    togglePanel();
  }
}

function closePanel() {
  if (isPanelOpen) {
    togglePanel();
  }
}

// Records date picker functionality
const recordsHeader = document.querySelector('.records h3');
const recordsList = document.querySelector('.records-list');
const dates = generateSampleDates();

let datePickerVisible = false;
const datePicker = document.createElement('div');
datePicker.className = 'date-picker';
datePicker.style.display = 'none';

dates.forEach(date => {
  const dateItem = document.createElement('li');
  dateItem.textContent = date;
  dateItem.addEventListener('click', () => {
    console.log('Selected date:', date);
    datePicker.style.display = 'none';
    datePickerVisible = false;
  });
  datePicker.appendChild(dateItem);
});

recordsHeader.addEventListener('click', () => {
  datePickerVisible = !datePickerVisible;
  datePicker.style.display = datePickerVisible ? 'block' : 'none';
});

document.querySelector('.records').appendChild(datePicker);

// Chat input functionality
const textarea = document.querySelector('.chat-input-box textarea');
const sendButton = document.querySelector('.send-button');

// Auto-resize textarea
textarea.addEventListener('input', function () {
  this.style.height = 'auto';
  this.style.height = (this.scrollHeight) + 'px';
});

// Handle Enter/Shift+Enter
textarea.addEventListener('keydown', function (e) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

// Send button click handler
sendButton.addEventListener('click', sendMessage);

function sendMessage() {
  const message = textarea.value.trim();
  if (message) {
    console.log('Message sent:', message);
    textarea.value = '';
    textarea.style.height = '24px';
    // Here you would typically send the message to a server
  }
}

let currentCameraToDelete = null;

function showDeleteModal(cameraId) {
  currentCameraToDelete = cameraId;
  document.getElementById('deleteCameraModal').style.display = 'flex';
}

function closeDeleteModal() {
  document.getElementById('deleteCameraModal').style.display = 'none';
  currentCameraToDelete = null;
}

function confirmDelete() {
  if (!currentCameraToDelete) return;

  const authToken = localStorage.getItem('authToken');
  const cameraId = currentCameraToDelete;
  console.log('Deleting camera with ID:', cameraId);

  fetch(`http://10.0.0.120:8000/api/cameras/${cameraId}/`, {
    method: 'DELETE',
    headers: {
      'Authorization': `Token ${authToken}`
    }
  })
    .then(() => {
      // Remove from localStorage
      const userCameras = JSON.parse(localStorage.getItem('userCameras')) || [];
      const updatedCameras = userCameras.filter(cam => cam.id !== cameraId);
      localStorage.setItem('userCameras', JSON.stringify(updatedCameras));

      // Trigger UI update
      const event = new Event('camerasUpdated');
      window.dispatchEvent(event);

      closeDeleteModal();
    })
    .catch(error => {
      console.error('Error deleting camera:', error);
      alert('Error deleting camera: ' + error.message);
      closeDeleteModal();
    });
}
