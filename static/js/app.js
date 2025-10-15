// Global state
let uploadedFilePath = null;

// DOM Elements
const fileInput = document.getElementById('fileInput');
const uploadArea = document.getElementById('uploadArea');
const uploadSection = document.getElementById('uploadSection');
const previewSection = document.getElementById('previewSection');
const previewImage = document.getElementById('previewImage');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');

// File Upload Handlers
fileInput.addEventListener('change', handleFileSelect);

uploadArea.addEventListener('click', () => {
    fileInput.click();
});

// Drag and Drop
uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        fileInput.files = files;
        handleFileSelect({ target: fileInput });
    }
});

// Handle File Selection
async function handleFileSelect(e) {
    const file = e.target.files[0];

    if (!file) return;

    // Validate file type
    const validTypes = ['image/png', 'image/jpeg', 'image/webp'];
    if (!validTypes.includes(file.type)) {
        alert('Please upload a PNG, JPG, or WEBP image');
        return;
    }

    // Validate file size (16MB)
    if (file.size > 16 * 1024 * 1024) {
        alert('File size must be less than 16MB');
        return;
    }

    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImage.src = e.target.result;
        uploadArea.style.display = 'none';
        previewSection.classList.remove('hidden');
    };
    reader.readAsDataURL(file);

    // Upload file to server
    await uploadFile(file);
}

// Upload File to Server
async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            uploadedFilePath = data.filepath;
            console.log('File uploaded:', uploadedFilePath);
        } else {
            throw new Error(data.error || 'Upload failed');
        }
    } catch (error) {
        console.error('Upload error:', error);
        alert('Failed to upload file: ' + error.message);
    }
}

// Remove Image
function removeImage() {
    fileInput.value = '';
    uploadedFilePath = null;
    previewImage.src = '';
    uploadArea.style.display = 'block';
    previewSection.classList.add('hidden');
}

// Generate Variations
async function generateVariations() {
    if (!uploadedFilePath) {
        alert('Please upload an image first');
        return;
    }

    // Get form values
    const adContext = document.getElementById('adContext').value;
    const numVariations = parseInt(document.getElementById('numVariations').value);
    const aspectRatio = document.getElementById('aspectRatio').value;
    const useReference = document.getElementById('useReference').checked;

    // Get selected variation types
    const variationTypes = [];
    document.querySelectorAll('input[name="variationType"]:checked').forEach(checkbox => {
        variationTypes.push(checkbox.value);
    });

    if (variationTypes.length === 0) {
        alert('Please select at least one variation type');
        return;
    }

    // Show loading state
    uploadSection.classList.add('hidden');
    loadingSection.classList.remove('hidden');
    resultsSection.classList.add('hidden');

    // Update loading text
    updateLoadingText('Analyzing your winning ad...', 'Understanding why it works');

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                filepath: uploadedFilePath,
                context: adContext,
                num_variations: numVariations,
                aspect_ratio: aspectRatio,
                variation_types: variationTypes,
                use_reference: useReference
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Generation failed');
        }

        // Show results
        displayResults(data);

    } catch (error) {
        console.error('Generation error:', error);
        alert('Failed to generate variations: ' + error.message);
        loadingSection.classList.add('hidden');
        uploadSection.classList.remove('hidden');
    }
}

// Update Loading Text
function updateLoadingText(main, sub) {
    document.getElementById('loadingText').textContent = main;
    document.getElementById('loadingSubtext').textContent = sub;
}

// Display Results
function displayResults(data) {
    // Hide loading, show results
    loadingSection.classList.add('hidden');
    resultsSection.classList.remove('hidden');

    // Display analysis
    const analysisContent = document.getElementById('analysisContent');
    analysisContent.textContent = data.analysis;

    // Display variations
    const variationsGrid = document.getElementById('variationsGrid');
    variationsGrid.innerHTML = '';

    data.variations.forEach(variation => {
        const card = createVariationCard(variation);
        variationsGrid.appendChild(card);
    });

    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Create Variation Card
function createVariationCard(variation) {
    const card = document.createElement('div');
    card.className = 'variation-card';

    if (variation.error) {
        // Error card
        card.innerHTML = `
            <div class="variation-info">
                <div class="variation-badge">Variation ${variation.id}</div>
                <div class="variation-description">${variation.description}</div>
                <div class="variation-error">
                    ⚠️ ${variation.error}
                </div>
            </div>
        `;
    } else {
        // Success card
        const tags = Object.entries(variation.elements).map(([key, value]) => {
            return `<span class="tag">${formatTag(key)}: ${value}</span>`;
        }).join('');

        card.innerHTML = `
            <img src="data:image/png;base64,${variation.image}" alt="Variation ${variation.id}" class="variation-image">
            <div class="variation-info">
                <div class="variation-badge">Variation ${variation.id}</div>
                <div class="variation-description">${variation.description}</div>
                <div class="variation-tags">
                    ${tags}
                </div>
                <button class="btn btn-secondary" onclick="downloadImage('${variation.image}', 'variation_${variation.id}.png')">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                        <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
                        <polyline points="7 10 12 15 17 10"></polyline>
                        <line x1="12" y1="15" x2="12" y2="3"></line>
                    </svg>
                    Download
                </button>
            </div>
        `;
    }

    return card;
}

// Format Tag Name
function formatTag(key) {
    return key.split('_').map(word =>
        word.charAt(0).toUpperCase() + word.slice(1)
    ).join(' ');
}

// Download Image
function downloadImage(base64Data, filename) {
    const link = document.createElement('a');
    link.href = `data:image/png;base64,${base64Data}`;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Reset App
function resetApp() {
    // Reset state
    removeImage();

    // Hide results, show upload
    resultsSection.classList.add('hidden');
    uploadSection.classList.remove('hidden');
    loadingSection.classList.add('hidden');

    // Reset form
    document.getElementById('adContext').value = '';
    document.getElementById('numVariations').value = '5';
    document.getElementById('aspectRatio').value = '1:1';
    document.getElementById('useReference').checked = true;

    // Reset checkboxes
    document.querySelectorAll('input[name="variationType"]').forEach(checkbox => {
        checkbox.checked = true;
    });

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Simulate loading progress (optional enhancement)
function simulateProgress() {
    const steps = [
        { text: 'Analyzing your ad...', sub: 'Understanding why it works', delay: 0 },
        { text: 'Generating variation prompts...', sub: 'Creating unique combinations', delay: 3000 },
        { text: 'Creating images with AI...', sub: 'This may take a minute', delay: 6000 },
        { text: 'Finalizing results...', sub: 'Almost done!', delay: 9000 }
    ];

    steps.forEach(step => {
        setTimeout(() => {
            updateLoadingText(step.text, step.sub);
        }, step.delay);
    });
}

// Initialize
console.log('Meta Ad Variation Generator - Ready');
