# 🛠️ Android Studio Setup Guide

Complete guide to set up your Android development environment and create the project.

## 📋 Prerequisites

### Required Software
- **Android Studio**: Hedgehog (2023.1.1) or later
- **JDK**: 17 or later
- **Android SDK**: API 24+ (Android 7.0+)
- **Git**: For version control

### System Requirements
- **RAM**: 8GB minimum (16GB recommended)
- **Disk Space**: 10GB free space
- **OS**: Windows 10+, macOS 10.14+, or Linux

## 🚀 Installation Steps

### Step 1: Install Android Studio

1. Download from: https://developer.android.com/studio
2. Run the installer
3. Follow the setup wizard
4. Install Android SDK, Android SDK Platform, and Android Virtual Device

### Step 2: Configure Android SDK

1. Open Android Studio
2. Go to **Settings** → **Appearance & Behavior** → **System Settings** → **Android SDK**
3. Install:
   - Android 14.0 (API 34) - Target SDK
   - Android 7.0 (API 24) - Minimum SDK
   - Android SDK Build-Tools
   - Android Emulator
   - Android SDK Platform-Tools

### Step 3: Create New Project

```
1. Open Android Studio
2. Click "New Project"
3. Select "Empty Activity" (Compose)
4. Configure:
   - Name: YourAppName
   - Package name: com.yourcompany.yourapp
   - Save location: Choose directory
   - Language: Kotlin
   - Minimum SDK: API 24 (Android 7.0)
   - Build configuration language: Kotlin DSL
5. Click "Finish"
```

## 📦 Project Configuration

### build.gradle.kts (Project level)

```kotlin
plugins {
    id("com.android.application") version "8.2.0" apply false
    id("org.jetbrains.kotlin.android") version "1.9.20" apply false
    id("com.google.dagger.hilt.android") version "2.50" apply false
}
```

### build.gradle.kts (App level)

```kotlin
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("kotlin-kapt")
    id("com.google.dagger.hilt.android")
}

android {
    namespace = "com.yourcompany.yourapp"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.yourcompany.yourapp"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
        vectorDrawables {
            useSupportLibrary = true
        }
        
        // API Base URL
        buildConfigField("String", "BASE_URL", "\"http://10.0.2.2:8000/api/v1/\"")
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
            buildConfigField("String", "BASE_URL", "\"https://your-api.com/api/v1/\"")
        }
    }
    
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    
    kotlinOptions {
        jvmTarget = "17"
    }
    
    buildFeatures {
        compose = true
        buildConfig = true
    }
    
    composeOptions {
        kotlinCompilerExtensionVersion = "1.5.4"
    }
    
    packaging {
        resources {
            excludes += "/META-INF/{AL2.0,LGPL2.1}"
        }
    }
}

dependencies {
    // Core Android
    implementation("androidx.core:core-ktx:1.12.0")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.7.0")
    implementation("androidx.activity:activity-compose:1.8.2")

    // Compose
    implementation(platform("androidx.compose:compose-bom:2024.01.00"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.material3:material3")
    
    // Lifecycle
    implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.7.0")
    implementation("androidx.lifecycle:lifecycle-runtime-compose:2.7.0")
    
    // Navigation
    implementation("androidx.navigation:navigation-compose:2.7.6")
    
    // Retrofit & OkHttp
    implementation("com.squareup.retrofit2:retrofit:2.9.0")
    implementation("com.squareup.retrofit2:converter-gson:2.9.0")
    implementation("com.squareup.okhttp3:okhttp:4.12.0")
    implementation("com.squareup.okhttp3:logging-interceptor:4.12.0")
    
    // Gson
    implementation("com.google.code.gson:gson:2.10.1")
    
    // Hilt (Dependency Injection)
    implementation("com.google.dagger:hilt-android:2.50")
    kapt("com.google.dagger:hilt-compiler:2.50")
    implementation("androidx.hilt:hilt-navigation-compose:1.1.0")
    
    // DataStore
    implementation("androidx.datastore:datastore-preferences:1.0.0")
    
    // Security
    implementation("androidx.security:security-crypto:1.1.0-alpha06")
    
    // Coroutines
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:1.7.3")
    
    // Coil (Image Loading)
    implementation("io.coil-kt:coil-compose:2.5.0")
    
    // Testing
    testImplementation("junit:junit:4.13.2")
    testImplementation("io.mockk:mockk:1.13.9")
    testImplementation("org.jetbrains.kotlinx:kotlinx-coroutines-test:1.7.3")
    androidTestImplementation("androidx.test.ext:junit:1.1.5")
    androidTestImplementation("androidx.test.espresso:espresso-core:3.5.1")
    androidTestImplementation(platform("androidx.compose:compose-bom:2024.01.00"))
    androidTestImplementation("androidx.compose.ui:ui-test-junit4")
    debugImplementation("androidx.compose.ui:ui-tooling")
    debugImplementation("androidx.compose.ui:ui-test-manifest")
}

kapt {
    correctErrorTypes = true
}
```

## 📱 AndroidManifest.xml Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <!-- Permissions -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />

    <application
        android:name=".MyApplication"
        android:allowBackup="true"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="@xml/backup_rules"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.YourApp"
        android:networkSecurityConfig="@xml/network_security_config"
        tools:targetApi="31">
        
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:theme="@style/Theme.YourApp">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>

</manifest>
```

## 🔒 Network Security Configuration

Create `res/xml/network_security_config.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <!-- Allow cleartext traffic for development -->
    <domain-config cleartextTrafficPermitted="true">
        <domain includeSubdomains="true">10.0.2.2</domain>
        <domain includeSubdomains="true">localhost</domain>
    </domain-config>
    
    <!-- Production: Use HTTPS only -->
    <domain-config cleartextTrafficPermitted="false">
        <domain includeSubdomains="true">your-api.com</domain>
    </domain-config>
</network-security-config>
```

## 🏗️ Create Project Structure

Create these packages in `src/main/java/com/yourcompany/yourapp/`:

```
app/
└── src/
    └── main/
        └── java/
            └── com/yourcompany/yourapp/
                ├── MyApplication.kt
                ├── MainActivity.kt
                ├── data/
                │   ├── api/
                │   ├── models/
                │   ├── repository/
                │   └── local/
                ├── domain/
                │   ├── models/
                │   ├── repository/
                │   └── usecases/
                ├── presentation/
                │   ├── auth/
                │   ├── profile/
                │   └── common/
                └── di/
```

## 🎯 Create Application Class

Create `MyApplication.kt`:

```kotlin
package com.yourcompany.yourapp

import android.app.Application
import dagger.hilt.android.HiltAndroidApp

@HiltAndroidApp
class MyApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        // Initialize app-wide components here
    }
}
```

## 🧪 Verify Setup

### Run the App

1. Click **Run** → **Run 'app'**
2. Select emulator or connected device
3. App should launch successfully

### Test Network Connection

Add this to MainActivity temporarily:

```kotlin
LaunchedEffect(Unit) {
    try {
        val url = URL("http://10.0.2.2:8000/health/")
        val connection = url.openConnection() as HttpURLConnection
        connection.requestMethod = "GET"
        val responseCode = connection.responseCode
        Log.d("Network", "Response Code: $responseCode")
    } catch (e: Exception) {
        Log.e("Network", "Error: ${e.message}")
    }
}
```

## ✅ Setup Checklist

- [ ] Android Studio installed
- [ ] Android SDK configured
- [ ] Project created
- [ ] Dependencies added
- [ ] Permissions configured
- [ ] Network security configured
- [ ] Project structure created
- [ ] Application class created
- [ ] App runs successfully
- [ ] Network connection works

## 🚀 Next Steps

1. **Read** `API_INTEGRATION.md` - Set up Retrofit
2. **Read** `AUTHENTICATION.md` - Implement JWT auth
3. **Read** `ARCHITECTURE.md` - Understand MVVM
4. **Start coding!**

## 🆘 Troubleshooting

### Gradle sync fails
```bash
# Clean and rebuild
./gradlew clean
./gradlew build
```

### Emulator won't start
- Check virtualization is enabled in BIOS
- Allocate more RAM to emulator
- Try creating a new AVD

### Cannot resolve dependencies
- Check internet connection
- Sync project with Gradle files
- Invalidate caches and restart

---

**Setup complete!** Ready for `API_INTEGRATION.md`
