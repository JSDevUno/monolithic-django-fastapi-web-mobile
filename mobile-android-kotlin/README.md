# 📱 Android Mobile App - Kotlin Documentation

Complete guide for building an Android mobile app that integrates with the Django + FastAPI backend.

## 📋 Overview

This directory contains **documentation only** for building an Android mobile application using Kotlin. Use these guides to build your own Android app that connects to the backend API.

## 🎯 What You'll Build

A native Android app with:
- ✅ User authentication (JWT)
- ✅ Profile management  
- ✅ Protected screens
- ✅ API integration
- ✅ Secure token storage
- ⚙️ Offline support (optional)
- 🔔 Push notifications (optional)

## 📚 Documentation Files

| File | Description |
|------|-------------|
| `README.md` | This file - Overview |
| `SETUP_GUIDE.md` | Android Studio & project setup |
| `API_INTEGRATION.md` | Backend API integration guide |
| `AUTHENTICATION.md` | JWT authentication implementation |
| `ARCHITECTURE.md` | Recommended app architecture |

## 🚀 Quick Start

1. **Read** `SETUP_GUIDE.md` - Set up Android Studio
2. **Read** `ARCHITECTURE.md` - Understand MVVM pattern
3. **Read** `API_INTEGRATION.md` - Learn API integration
4. **Read** `AUTHENTICATION.md` - Implement JWT auth
5. **Build** your app following the guides

## 🏗️ Recommended Tech Stack

### Core
- **Language**: Kotlin
- **Min SDK**: 24 (Android 7.0)
- **Target SDK**: 34 (Android 14)

### Architecture
- **Pattern**: MVVM (Model-View-ViewModel)
- **DI**: Hilt or Koin
- **Navigation**: Jetpack Navigation Component

### UI
- **Framework**: Jetpack Compose (recommended)
- **Design**: Material Design 3
- **Icons**: Material Icons

### Networking
- **HTTP Client**: Retrofit 2
- **JSON Parser**: Gson or Moshi
- **Interceptors**: OkHttp3

### Storage
- **Preferences**: DataStore (Preferences)
- **Secure Storage**: EncryptedSharedPreferences
- **Database**: Room (optional, for offline)

### Async
- **Coroutines**: Kotlin Coroutines
- **Flow**: StateFlow, SharedFlow

## 🔐 Backend API

### Base URL
```kotlin
// For Android Emulator
const val BASE_URL = "http://10.0.2.2:8000/api/v1/"

// For Real Device (same network)
const val BASE_URL = "http://YOUR_COMPUTER_IP:8000/api/v1/"

// For Production
const val BASE_URL = "https://your-api.com/api/v1/"
```

### Available Endpoints

#### Authentication
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/auth/register` | Register new user | No |
| POST | `/auth/login` | Login user | No |
| POST | `/auth/refresh` | Refresh access token | Yes (refresh token) |
| POST | `/auth/logout` | Logout user | Yes |

#### User Profile
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/users/me` | Get current user profile | Yes |
| PUT | `/users/me` | Update user profile | Yes |

#### ID Verification
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/users/me/verification-status` | Get ID verification status | Yes |
| POST | `/users/me/upload-id` | Upload ID document | Yes |

#### Admin (Staff Only)
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/admin/users` | List all users | Yes (Staff) |
| GET | `/admin/stats` | Get system statistics | Yes (Staff) |
| GET | `/admin/pending-verifications` | Get pending ID verifications | Yes (Staff) |
| POST | `/admin/verify-id/{user_id}` | Approve/reject ID verification | Yes (Staff) |
| POST | `/admin/unverify-user/{user_id}` | Reset user verification | Yes (Staff) |

## 📱 App Features

### Must Have
- [x] User registration
- [x] User login
- [x] JWT token management
- [x] Token refresh
- [x] Logout
- [x] View profile
- [x] Edit profile
- [x] ID verification upload
- [x] Verification status tracking

### Nice to Have
- [ ] Biometric authentication
- [ ] Social login (Google, Facebook)
- [ ] Push notifications
- [ ] Offline mode
- [ ] Dark theme
- [ ] Multi-language support
- [ ] Camera integration for ID capture
- [ ] Image compression before upload

## 🎨 Recommended Project Structure

```
app/
├── data/
│   ├── api/
│   │   ├── ApiService.kt
│   │   ├── AuthInterceptor.kt
│   │   └── MultipartHelper.kt
│   ├── models/
│   │   ├── User.kt
│   │   ├── LoginRequest.kt
│   │   ├── TokenResponse.kt
│   │   ├── VerificationStatus.kt
│   │   └── IDUploadRequest.kt
│   ├── repository/
│   │   ├── AuthRepository.kt
│   │   ├── UserRepository.kt
│   │   └── VerificationRepository.kt
│   └── local/
│       └── TokenManager.kt
│
├── domain/
│   ├── models/
│   │   └── User.kt
│   ├── repository/
│   │   └── IAuthRepository.kt
│   └── usecases/
│       ├── LoginUseCase.kt
│       └── GetProfileUseCase.kt
│
├── presentation/
│   ├── auth/
│   │   ├── login/
│   │   │   ├── LoginScreen.kt
│   │   │   └── LoginViewModel.kt
│   │   └── register/
│   │       ├── RegisterScreen.kt
│   │       └── RegisterViewModel.kt
│   ├── profile/
│   │   ├── ProfileScreen.kt
│   │   └── ProfileViewModel.kt
│   ├── verification/
│   │   ├── IDVerificationScreen.kt
│   │   ├── IDVerificationViewModel.kt
│   │   └── CameraPreviewScreen.kt
│   ├── common/
│   │   └── components/
│   └── MainActivity.kt
│
└── di/
    ├── AppModule.kt
    ├── NetworkModule.kt
    └── RepositoryModule.kt
```

## 🔒 Security Best Practices

### 1. Token Storage
```kotlin
// Use EncryptedSharedPreferences
val masterKey = MasterKey.Builder(context)
    .setKeyScheme(MasterKey.KeyScheme.AES256_GCM)
    .build()

val securePrefs = EncryptedSharedPreferences.create(
    context,
    "secure_prefs",
    masterKey,
    EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
    EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM
)
```

### 2. Network Security
```xml
<!-- res/xml/network_security_config.xml -->
<network-security-config>
    <domain-config cleartextTrafficPermitted="false">
        <domain includeSubdomains="true">your-api.com</domain>
    </domain-config>
</network-security-config>
```

### 3. ProGuard Rules
```proguard
# Retrofit
-keepattributes Signature
-keepattributes *Annotation*
-keep class retrofit2.** { *; }

# Gson
-keep class com.google.gson.** { *; }
-keep class * implements com.google.gson.TypeAdapter
```

## 📖 Learning Resources

### Kotlin
- [Kotlin Documentation](https://kotlinlang.org/docs/home.html)
- [Kotlin Koans](https://play.kotlinlang.org/koans)

### Android
- [Android Developers](https://developer.android.com/)
- [Jetpack Compose](https://developer.android.com/jetpack/compose)
- [Android Architecture Guide](https://developer.android.com/topic/architecture)

### Libraries
- [Retrofit](https://square.github.io/retrofit/)
- [Hilt](https://dagger.dev/hilt/)
- [Room](https://developer.android.com/training/data-storage/room)

## 🧪 Testing

### Unit Tests
```kotlin
@Test
fun `login with valid credentials returns success`() = runTest {
    val result = authRepository.login("test@example.com", "password123")
    assertTrue(result.isSuccess)
}
```

### UI Tests
```kotlin
@Test
fun loginScreen_validCredentials_navigatesToHome() {
    composeTestRule.onNodeWithText("Email").performTextInput("test@example.com")
    composeTestRule.onNodeWithText("Password").performTextInput("password123")
    composeTestRule.onNodeWithText("Login").performClick()
    composeTestRule.onNodeWithText("Welcome").assertIsDisplayed()
}
```

## 🚀 Next Steps

1. **Set up Android Studio** → Read `SETUP_GUIDE.md`
2. **Create new project** → Follow recommended structure
3. **Implement API integration** → Read `API_INTEGRATION.md`
4. **Implement authentication** → Read `AUTHENTICATION.md`
5. **Build UI screens** → Use Jetpack Compose
6. **Test thoroughly** → Write unit and UI tests
7. **Deploy to Play Store** → Follow deployment guide

## 💡 Pro Tips

- Start with authentication first
- Use Jetpack Compose for modern UI
- Implement proper error handling
- Add loading states everywhere
- Test on real devices, not just emulator
- Follow Material Design guidelines
- Keep security in mind from day one
- Use ProGuard/R8 for release builds

## 🆘 Common Issues

### Cannot connect to backend
**Problem**: App can't reach `localhost:8000`

**Solution**: 
- Use `10.0.2.2:8000` for Android Emulator
- Use your computer's IP for real device
- Check network permissions in AndroidManifest.xml

### Token expired errors
**Problem**: Getting 401 Unauthorized

**Solution**:
- Implement token refresh logic
- Handle 401 responses globally
- Redirect to login when token invalid

### Build errors
**Problem**: Gradle build fails

**Solution**:
- Clean and rebuild project
- Invalidate caches and restart
- Check dependency versions compatibility

## 📞 Support

- **Backend API Issues**: See `../ULTIMATE_SETUP_GUIDE.md`
- **API Documentation**: See `../READY_MADE_APIS_SUMMARY.md`
- **Authentication**: See `../AUTHENTICATION_FIXED.md`

---

**Ready to build?** Start with `SETUP_GUIDE.md`!

## 🆔 ID Verification Feature

### Implementation Guide

1. **Add Camera Permission**
```xml
<!-- AndroidManifest.xml -->
<uses-permission android:name="android.permission.CAMERA" />
<uses-feature android:name="android.hardware.camera" android:required="false" />
```

2. **Create Verification Models**
```kotlin
data class VerificationStatus(
    val status: String, // "not_submitted", "pending", "approved", "rejected"
    val documentType: String?,
    val submittedAt: String?,
    val reviewedAt: String?,
    val rejectionReason: String?,
    val hasDocument: Boolean
)
```

3. **Upload ID Document**
```kotlin
suspend fun uploadID(file: File, documentType: String): Result<Unit> {
    val requestFile = file.asRequestBody("image/*".toMediaTypeOrNull())
    val body = MultipartBody.Part.createFormData("id_document", file.name, requestFile)
    val type = documentType.toRequestBody("text/plain".toMediaTypeOrNull())
    
    return try {
        apiService.uploadID(body, type)
        Result.success(Unit)
    } catch (e: Exception) {
        Result.failure(e)
    }
}
```

4. **Check Verification Status**
```kotlin
suspend fun getVerificationStatus(): VerificationStatus {
    return apiService.getVerificationStatus()
}
```

5. **UI States**
- **Not Submitted**: Show upload button
- **Pending**: Show "Under Review" message
- **Approved**: Show success checkmark
- **Rejected**: Show reason and "Upload New Document" button

### Required Dependencies
```gradle
// Camera
implementation "androidx.camera:camera-camera2:1.3.0"
implementation "androidx.camera:camera-lifecycle:1.3.0"
implementation "androidx.camera:camera-view:1.3.0"

// Image Compression
implementation "id.zelory:compressor:3.0.1"

// Multipart Upload
implementation "com.squareup.okhttp3:okhttp:4.12.0"
```

---

**Status**: 📚 Documentation Ready  
**Last Updated**: December 5, 2025  
**Backend API**: http://localhost:8000/api/v1  
**Features**: Auth, Profile, ID Verification, Admin Panel
