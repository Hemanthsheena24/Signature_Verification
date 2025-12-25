// JavaScript for enhanced user experience
document.addEventListener('DOMContentLoaded', function() {
    const fileInputs = document.querySelectorAll('input[type="file"]');
    const dropZones = document.querySelectorAll('.file-input-wrapper');
    const verifyBtn = document.getElementById('verify-btn');
    const form = document.querySelector('.upload-form');
    
    // File input change handler
    fileInputs.forEach(input => {
        input.addEventListener('change', function(e) {
            handleFileSelect(e.target);
        });
        
        // Store original text
        const textSpan = input.nextElementSibling.querySelector('.text');
        textSpan.dataset.original = textSpan.textContent;
    });
    
    // Drag and drop functionality
    dropZones.forEach((zone, index) => {
        const input = zone.querySelector('input[type="file"]');
        
        zone.addEventListener('dragover', function(e) {
            e.preventDefault();
            zone.classList.add('dragover');
        });
        
        zone.addEventListener('dragleave', function(e) {
            e.preventDefault();
            zone.classList.remove('dragover');
        });
        
        zone.addEventListener('drop', function(e) {
            e.preventDefault();
            zone.classList.remove('dragover');
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                input.files = files;
                handleFileSelect(input);
            }
        });
    });
    
    function handleFileSelect(input) {
        const file = input.files[0];
        const label = input.nextElementSibling;
        const textSpan = label.querySelector('.text');
        const subtextSpan = label.querySelector('.subtext');
        
        if (file) {
            textSpan.textContent = file.name;
            subtextSpan.textContent = `Size: ${formatFileSize(file.size)}`;
            label.style.borderColor = '#4caf50';
            label.style.background = 'linear-gradient(135deg, #e8f5e8 0%, #f1f8e9 100%)';
            animateSuccess(label);
        } else {
            textSpan.textContent = textSpan.dataset.original;
            subtextSpan.textContent = 'or drag and drop here';
            label.style.borderColor = '#ddd';
            label.style.background = 'linear-gradient(135deg, #f9f9f9 0%, #f0f0f0 100%)';
        }
    }
    
    function formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    }
    
    function animateSuccess(element) {
        element.style.animation = 'bounce 0.6s ease';
        setTimeout(() => {
            element.style.animation = '';
        }, 600);
    }
    
    // Add loading animation to button
    form.addEventListener('submit', function(e) {
        const originalFile = document.getElementById('original').files[0];
        const testFile = document.getElementById('test').files[0];
        
        if (!originalFile || !testFile) {
            e.preventDefault();
            alert('Please select both signature files.');
            return;
        }
        
        verifyBtn.classList.add('loading');
        verifyBtn.querySelector('.btn-text').textContent = 'Processing...';
    });
    
    // Add floating animation to icons
    const icons = document.querySelectorAll('.icon');
    icons.forEach((icon, index) => {
        icon.style.animation = `float 3s ease-in-out ${index * 0.5}s infinite`;
    });
});

@keyframes bounce {
    0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
    40% { transform: translateY(-10px); }
    60% { transform: translateY(-5px); }
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}