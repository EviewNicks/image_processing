🚀 Cara Menjalankan Project & Evaluasi Performa

📋 Step-by-Step Running Instructions

1. Persiapkan Environment

# Pastikan di direktori project

cd D:\2-Project\pengolahan_citra

# Install dependencies

pip install -r requirements.txt

# Initialize database

python init_db.py

2. Jalankan Application

# Method 1: Direct Python

python run.py

# Method 2: Flask CLI

set FLASK_APP=run.py
flask run

Expected Output:
[SUCCESS] Database initialized successfully!
[INFO] Current images in database: 0
[SUCCESS] Database connection verified!
[SUCCESS] Database setup completed!

- Running on http://127.0.0.1:5000
- Debug mode: on

3. Access Application

- Home Page: http://127.0.0.1:5000/
- Processing: http://127.0.0.1:5000/process
- Gallery: http://127.0.0.1:5000/gallery

---

🧪 Manual Testing Workflow

Test 1: Basic Functionality

# Test 1.1 - Homepage Loading

# Buka http://127.0.0.1:5000/

# ✓ Check glassmorphism design loaded

# ✓ Check navigation links work

# ✓ Check responsive layout

# Test 1.2 - Processing Page

# Buka http://127.0.0.1:5000/process

# ✓ Check filter options displayed (8 filters)

# ✓ Check upload area visible

# ✓ Check drag-drop functionality

Test 2: Upload & Filter Workflow

# Test 2.1 - Upload Validation

# 1. Upload valid image (JPG/PNG under 16MB)

# ✓ Success: Image preview appears

# ✓ Check file info displayed correctly

# 2. Upload invalid file (PDF/DOC)

# ✓ Error: "File type not allowed"

# 3. Upload oversized file (>16MB)

# ✓ Error: "File too large"

# Test 2.2 - Filter Application

# 1. Click each filter (8 filters)

# ✓ Check preview generated for each filter

# ✓ Check parameter sliders for blur/sharpen/brightness/contrast

# 2. Apply filter

# ✓ Success: "Filter berhasil diterapkan!"

# ✓ Check download link appears

# ✓ Check image saved to database

Test 3: Gallery Functionality

# Test 3.1 - Gallery Display

# Buka http://127.0.0.1:5000/gallery

# ✓ Check processed images displayed in grid

# ✓ Check filter badges visible

# ✓ Check pagination working

# Test 3.2 - Image Detail

# Click any image in gallery

# ✓ Check detail modal opens

# ✓ Check download button works

# ✓ Check delete functionality

---

📊 Evaluasi Performa Manual

1. Upload Performance Test

# Test dengan berbagai ukuran file:

# - Small file (<100KB): ✓ <1 second

# - Medium file (1-5MB): ✓ <3 seconds

# - Large file (10-15MB): ✓ <5 seconds

# Monitor di browser:

# - Network tab: Upload time

# - Console: Error messages

# - Memory usage: No leaks

2. Filter Performance Test

# Test processing time per filter:

# - Grayscale: ✓ <1 second

# - Blur: ✓ <2 seconds

# - Sharpen: ✓ <1 second

# - Edge Detection: ✓ <2 seconds

# - Brightness/Contrast: ✓ <1 second

# - Sepia: ✓ <1 second

# - Invert: ✓ <1 second

# Preview generation:

# ✓ Real-time preview within 2 seconds

3. Database Performance Test

# Monitor database operations:

# - Image insertion: <100ms

# - Gallery loading: <500ms

# - Search/filter: <200ms

# - Pagination: <300ms

4. UI/UX Performance Test

# Test responsiveness:

# ✓ Desktop (1920x1080): Perfect layout

# ✓ Tablet (768x1024): Good layout

# ✓ Mobile (375x667): Usable layout

# Test animations:

# ✓ Glassmorphism effects smooth (60fps)

# ✓ Hover states responsive

# ✓ Loading indicators visible

---

🔧 Performance Monitoring Tools

Browser Developer Tools

// 1. Network Tab
// Monitor: Upload/download speeds
// Check: API response times
// Verify: No failed requests

// 2. Performance Tab
// Check: Page load time
// Monitor: Memory usage
// Analyze: JavaScript execution

// 3. Console Tab
// Check: Error messages
// Monitor: Warnings
// Verify: Success messages

Manual Performance Metrics

# Key Metrics to Monitor:

# 1. Page Load Time: <2 seconds

# 2. Image Upload Time: <5 seconds

# 3. Filter Processing Time: <3 seconds

# 4. Memory Usage: <100MB peak

# 5. CPU Usage: <50% during processing

# 6. Error Rate: <1%

---

🚨 Common Issues & Troubleshooting

Issue 1: Upload Failed

# Symptoms:

# - "Upload failed" error

# - No preview displayed

# Solutions:

# 1. Check file size (<16MB)

# 2. Check file format (JPG/PNG/BMP/GIF)

# 3. Check disk space

# 4. Check permissions

Issue 2: Filter Error

# Symptoms:

# - "Filter application failed"

# - Preview not generating

# Solutions:

# 1. Check image integrity

# 2. Check memory usage

# 3. Try smaller image

# 4. Restart application

Issue 3: Gallery Empty

# Symptoms:

# - No images in gallery

# - Database connection error

# Solutions:

# 1. Run `python init_db.py`

# 2. Check database file exists

# 3. Verify successful filter application

# 4. Check file permissions

---

📈 Performance Optimization Checklist

✅ Expected Performance Standards

- Page Load: <2 seconds
- Upload: <5 seconds (15MB max)
- Filter Processing: <3 seconds
- Gallery Loading: <1 second
- Memory Usage: <100MB
- Error Rate: <1%

🔧 Optimization Tips

# 1. Image Optimization

# ✓ Auto-resize large images

# ✓ Compress JPEG quality

# ✓ Generate thumbnails

# 2. Database Optimization

# ✓ Use pagination

# ✓ Implement caching

# ✓ Optimize queries

# 3. Frontend Optimization

# ✓ Lazy loading images

# ✓ Minimize CSS/JS

# ✓ Enable compression

---

🎯 Success Criteria

✅ Application is Ready When:

- All pages load without errors
- Upload workflow complete end-to-end
- All 8 filters work correctly
- Gallery displays processed images
- Download functionality works
- Mobile responsive
- Error handling works
- Performance within acceptable limits
