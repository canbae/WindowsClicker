# GitHub Upload Guide / GitHub'a Yükleme Rehberi

## English Instructions

### Step 1: Initialize Git Repository
```bash
cd c:\Users\osman\Desktop\click
git init
```

### Step 2: Add Files
```bash
git add .
```

### Step 3: Create Initial Commit
```bash
git commit -m "Initial commit: Auto Clicker Pro application"
```

### Step 4: Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `auto-clicker-pro` (or your preferred name)
3. Description: "A modern Windows auto-clicker with unlimited speed and advanced features"
4. Choose **Public** (for open source) or **Private**
5. **DO NOT** check "Initialize with README" (we already have one)
6. Click "Create repository"

### Step 5: Connect to GitHub
Replace `yourusername` with your GitHub username:
```bash
git remote add origin https://github.com/yourusername/auto-clicker-pro.git
git branch -M main
git push -u origin main
```

### Step 6: Create a Release (Optional)
1. Go to your repository on GitHub
2. Click "Releases" → "Create a new release"
3. Tag version: `v1.0.0`
4. Release title: `Auto Clicker Pro v1.0.0`
5. Upload `dist/AutoClickerPro.exe` as a release asset
6. Click "Publish release"

---

## Türkçe Talimatlar

### Adım 1: Git Deposunu Başlat
```bash
cd c:\Users\osman\Desktop\click
git init
```

### Adım 2: Dosyaları Ekle
```bash
git add .
```

### Adım 3: İlk Commit'i Oluştur
```bash
git commit -m "Initial commit: Auto Clicker Pro application"
```

### Adım 4: GitHub Deposu Oluştur
1. https://github.com/new adresine git
2. Depo adı: `auto-clicker-pro` (veya istediğin isim)
3. Açıklama: "A modern Windows auto-clicker with unlimited speed and advanced features"
4. **Public** seç (açık kaynak için) veya **Private**
5. "Initialize with README" seçeneğini **İŞARETLEME** (zaten var)
6. "Create repository" butonuna tıkla

### Adım 5: GitHub'a Bağlan
`yourusername` yerine GitHub kullanıcı adını yaz:
```bash
git remote add origin https://github.com/yourusername/auto-clicker-pro.git
git branch -M main
git push -u origin main
```

### Adım 6: Release Oluştur (İsteğe Bağlı)
1. GitHub'daki depona git
2. "Releases" → "Create a new release" tıkla
3. Tag version: `v1.0.0`
4. Release başlığı: `Auto Clicker Pro v1.0.0`
5. `dist/AutoClickerPro.exe` dosyasını release asset olarak yükle
6. "Publish release" tıkla

---

## Files Included / Dahil Edilen Dosyalar

✅ README.md (English)
✅ LICENSE (MIT License)
✅ .gitignore (excludes build files)
✅ auto_clicker.py (source code)
✅ requirements.txt
✅ auto_clicker.spec (PyInstaller config)
✅ build.bat (build script)
✅ icon.ico (app icon)

## What Gets Uploaded / Yüklenecek Dosyalar

The `.gitignore` file will automatically exclude:
- `build/` folder (temporary build files)
- `dist/` folder (executable - upload separately as release)
- `__pycache__/` and other temporary files

**Note**: Upload the `.exe` file separately as a GitHub Release, not in the main repository.

**Not**: `.exe` dosyasını ana depoya değil, GitHub Release olarak ayrı yükleyin.
