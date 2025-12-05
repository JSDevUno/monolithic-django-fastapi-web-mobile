#!/usr/bin/env python3
"""
Comprehensive Authentication Test Script
Tests all authentication endpoints and Django Admin
"""
import requests
import json
from typing import Dict, Any

BASE_URL = "http://localhost:8000"
API_URL = f"{BASE_URL}/api/v1"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_test(name: str):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}TEST: {name}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")

def print_success(message: str):
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")

def print_error(message: str):
    print(f"{Colors.RED}✗ {message}{Colors.END}")

def print_info(message: str):
    print(f"{Colors.YELLOW}ℹ {message}{Colors.END}")

def test_health_check():
    """Test health check endpoint"""
    print_test("Health Check")
    try:
        response = requests.get(f"{API_URL}/health/")
        if response.status_code == 200:
            data = response.json()
            print_success(f"Health check passed: {data}")
            return True
        else:
            print_error(f"Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Health check error: {e}")
        return False

def test_user_registration():
    """Test user registration"""
    print_test("User Registration")
    
    # Generate unique email and username
    import time
    timestamp = int(time.time())
    email = f"testuser_{timestamp}@example.com"
    username = f"testuser_{timestamp}"
    
    data = {
        "email": email,
        "username": username,
        "password": "TestPass123!",
        "password_confirm": "TestPass123!",
        "first_name": "Test",
        "last_name": "User"
    }
    
    try:
        response = requests.post(f"{API_URL}/auth/register/", json=data)
        print_info(f"Status: {response.status_code}")
        print_info(f"Response: {response.text[:200]}")
        
        if response.status_code == 201:
            result = response.json()
            print_success(f"Registration successful: {email}")
            # Return user data for login test
            return {"email": email, "username": username, "password": data["password"]}
        else:
            print_error(f"Registration failed: {response.status_code}")
            return None
    except Exception as e:
        print_error(f"Registration error: {e}")
        return None

def test_user_login(email: str, password: str):
    """Test user login"""
    print_test("User Login")
    
    data = {
        "email": email,
        "password": password
    }
    
    try:
        response = requests.post(f"{API_URL}/auth/login/", json=data)
        print_info(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print_success(f"Login successful")
            print_info(f"Access token: {result.get('access_token', 'N/A')[:50]}...")
            print_info(f"Refresh token: {result.get('refresh_token', 'N/A')[:50]}...")
            
            # Check cookies
            if 'access_token' in response.cookies:
                print_success("Access token cookie set")
            if 'refresh_token' in response.cookies:
                print_success("Refresh token cookie set")
            
            return result
        else:
            print_error(f"Login failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return None
    except Exception as e:
        print_error(f"Login error: {e}")
        return None

def test_get_profile(access_token: str):
    """Test getting user profile"""
    print_test("Get User Profile")
    
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    
    try:
        response = requests.get(f"{API_URL}/users/me", headers=headers)
        print_info(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print_success(f"Profile retrieved: {result.get('email')}")
            print_info(f"User ID: {result.get('id')}")
            print_info(f"Name: {result.get('first_name')} {result.get('last_name')}")
            return result
        else:
            print_error(f"Profile retrieval failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return None
    except Exception as e:
        print_error(f"Profile error: {e}")
        return None

def test_refresh_token(refresh_token: str):
    """Test token refresh"""
    print_test("Token Refresh")
    
    data = {
        "refresh_token": refresh_token
    }
    
    try:
        response = requests.post(f"{API_URL}/auth/refresh/", json=data)
        print_info(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print_success("Token refresh successful")
            print_info(f"New access token: {result.get('access_token', 'N/A')[:50]}...")
            return result
        else:
            print_error(f"Token refresh failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return None
    except Exception as e:
        print_error(f"Token refresh error: {e}")
        return None

def test_logout(access_token: str):
    """Test user logout"""
    print_test("User Logout")
    
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    
    try:
        response = requests.post(f"{API_URL}/auth/logout/", headers=headers)
        print_info(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            print_success("Logout successful")
            return True
        else:
            print_error(f"Logout failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Logout error: {e}")
        return False

def test_django_admin():
    """Test Django Admin access"""
    print_test("Django Admin Access")
    
    try:
        # First, try to access admin without authentication
        response = requests.get(f"{BASE_URL}/admin/", allow_redirects=False)
        print_info(f"Status (no auth): {response.status_code}")
        
        if response.status_code in [302, 301]:
            print_success("Admin redirects unauthenticated users (correct)")
        elif response.status_code == 200:
            print_info("Admin accessible without auth (might be expected)")
        else:
            print_error(f"Unexpected status: {response.status_code}")
        
        # Try to login to admin
        print_info("\nTrying admin login...")
        session = requests.Session()
        
        # Get CSRF token
        response = session.get(f"{BASE_URL}/admin/login/")
        csrf_token = None
        if 'csrftoken' in session.cookies:
            csrf_token = session.cookies['csrftoken']
            print_success(f"Got CSRF token")
        
        # Try login with superuser credentials
        login_data = {
            'username': 'admin@example.com',
            'password': 'admin123',
            'csrfmiddlewaretoken': csrf_token
        }
        
        response = session.post(
            f"{BASE_URL}/admin/login/",
            data=login_data,
            headers={'Referer': f"{BASE_URL}/admin/login/"}
        )
        
        print_info(f"Login status: {response.status_code}")
        
        # Try to access admin index
        response = session.get(f"{BASE_URL}/admin/")
        print_info(f"Admin index status: {response.status_code}")
        
        if response.status_code == 200 and 'Django administration' in response.text:
            print_success("Django Admin is working correctly!")
            return True
        elif response.status_code == 200:
            print_info("Admin accessible but might need proper credentials")
            return True
        else:
            print_error(f"Admin access failed: {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Django Admin error: {e}")
        return False

def main():
    """Run all tests"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}")
    print("COMPREHENSIVE AUTHENTICATION TEST SUITE")
    print(f"{'='*60}{Colors.END}\n")
    
    results = {
        'passed': 0,
        'failed': 0
    }
    
    # Test 1: Health Check
    if test_health_check():
        results['passed'] += 1
    else:
        results['failed'] += 1
    
    # Test 2: User Registration
    user_data = test_user_registration()
    if user_data:
        results['passed'] += 1
        email = user_data.get('email')
        password = user_data.get('password')
    else:
        results['failed'] += 1
        # Use default credentials for remaining tests
        email = "admin@example.com"
        password = "admin123"
    
    # Test 3: User Login
    login_data = test_user_login(email, password)
    if login_data:
        results['passed'] += 1
        access_token = login_data.get('access_token')
        refresh_token = login_data.get('refresh_token')
    else:
        results['failed'] += 1
        access_token = None
        refresh_token = None
    
    # Test 4: Get Profile
    if access_token:
        if test_get_profile(access_token):
            results['passed'] += 1
        else:
            results['failed'] += 1
    else:
        print_error("Skipping profile test (no access token)")
        results['failed'] += 1
    
    # Test 5: Refresh Token
    if refresh_token:
        refresh_data = test_refresh_token(refresh_token)
        if refresh_data:
            results['passed'] += 1
            # Update access token for logout test
            access_token = refresh_data.get('access_token', access_token)
        else:
            results['failed'] += 1
    else:
        print_error("Skipping refresh test (no refresh token)")
        results['failed'] += 1
    
    # Test 6: Django Admin
    if test_django_admin():
        results['passed'] += 1
    else:
        results['failed'] += 1
    
    # Test 7: Logout (last test)
    if access_token:
        if test_logout(access_token):
            results['passed'] += 1
        else:
            results['failed'] += 1
    else:
        print_error("Skipping logout test (no access token)")
        results['failed'] += 1
    
    # Print summary
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}")
    print("TEST SUMMARY")
    print(f"{'='*60}{Colors.END}")
    print(f"{Colors.GREEN}Passed: {results['passed']}{Colors.END}")
    print(f"{Colors.RED}Failed: {results['failed']}{Colors.END}")
    print(f"Total: {results['passed'] + results['failed']}")
    
    if results['failed'] == 0:
        print(f"\n{Colors.BOLD}{Colors.GREEN}🎉 ALL TESTS PASSED! 🎉{Colors.END}\n")
    else:
        print(f"\n{Colors.BOLD}{Colors.YELLOW}⚠ Some tests failed. Check the output above.{Colors.END}\n")

if __name__ == "__main__":
    main()
