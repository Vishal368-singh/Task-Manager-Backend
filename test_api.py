"""
Sample API Test Script
This script demonstrates how to use the Task Manager API

Make sure the server is running before executing this script:
    python main.py

Then run this script:
    python test_api.py
"""

import httpx
import json
from typing import Optional

BASE_URL = "http://localhost:8000"

class TaskManagerClient:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.client = httpx.Client()
        self.access_token: Optional[str] = None
    
    def _get_headers(self) -> dict:
        headers = {"Content-Type": "application/json"}
        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        return headers
    
    # Auth endpoints
    def signup(self, email: str, password: str, first_name: str, last_name: str):
        """Create a new user account"""
        response = self.client.post(
            f"{self.base_url}/api/auth/signup",
            json={
                "email": email,
                "password": password,
                "firstName": first_name,
                "lastName": last_name
            }
        )
        print(f"Signup: {response.status_code}")
        data = response.json()
        if data.get("success"):
            self.access_token = data["data"]["accessToken"]
            print(f"✓ Signed up as {email}")
            print(f"✓ Token: {self.access_token[:20]}...")
        else:
            print(f"✗ Error: {data.get('message')}")
        return data
    
    def login(self, email: str, password: str):
        """Login with email and password"""
        response = self.client.post(
            f"{self.base_url}/api/auth/login",
            json={"email": email, "password": password}
        )
        print(f"Login: {response.status_code}")
        data = response.json()
        if data.get("success"):
            self.access_token = data["data"]["accessToken"]
            print(f"✓ Logged in as {email}")
        else:
            print(f"✗ Error: {data.get('message')}")
        return data
    
    def get_me(self):
        """Get current user information"""
        response = self.client.get(
            f"{self.base_url}/api/auth/me",
            headers=self._get_headers()
        )
        print(f"Get Me: {response.status_code}")
        return response.json()
    
    # Project endpoints
    def create_project(self, name: str, description: str = ""):
        """Create a new project"""
        response = self.client.post(
            f"{self.base_url}/api/projects",
            json={"name": name, "description": description},
            headers=self._get_headers()
        )
        print(f"Create Project: {response.status_code}")
        data = response.json()
        if data.get("success"):
            print(f"✓ Created project: {data['data']['name']}")
        return data
    
    def get_projects(self):
        """Get all projects"""
        response = self.client.get(
            f"{self.base_url}/api/projects",
            headers=self._get_headers()
        )
        print(f"Get Projects: {response.status_code}")
        return response.json()
    
    # Task endpoints
    def create_task(self, project_id: str, title: str, description: str = "", priority: str = "medium"):
        """Create a new task"""
        response = self.client.post(
            f"{self.base_url}/api/tasks",
            json={
                "projectId": project_id,
                "title": title,
                "description": description,
                "priority": priority,
                "status": "todo"
            },
            headers=self._get_headers()
        )
        print(f"Create Task: {response.status_code}")
        data = response.json()
        if data.get("success"):
            print(f"✓ Created task: {data['data']['title']}")
        return data
    
    def get_dashboard_stats(self):
        """Get dashboard statistics"""
        response = self.client.get(
            f"{self.base_url}/api/tasks/stats",
            headers=self._get_headers()
        )
        print(f"Get Stats: {response.status_code}")
        return response.json()
    
    def close(self):
        """Close the HTTP client"""
        self.client.close()


def main():
    """Run sample API tests"""
    print("=" * 50)
    print("Task Manager API - Sample Test")
    print("=" * 50)
    print()
    
    client = TaskManagerClient()
    
    try:
        # 1. Signup
        print("1. Testing Signup...")
        print("-" * 50)
        signup_result = client.signup(
            email="testuser@example.com",
            password="SecurePass123!",
            first_name="Test",
            last_name="User"
        )
        print()
        
        # 2. Get current user
        print("2. Getting Current User...")
        print("-" * 50)
        me = client.get_me()
        print(json.dumps(me, indent=2))
        print()
        
        # 3. Create a project
        print("3. Creating a Project...")
        print("-" * 50)
        project_result = client.create_project(
            name="My First Project",
            description="This is my first task manager project"
        )
        project_id = project_result["data"]["id"]
        print()
        
        # 4. Get all projects
        print("4. Getting All Projects...")
        print("-" * 50)
        projects = client.get_projects()
        print(f"✓ Found {projects['data']['total']} project(s)")
        print()
        
        # 5. Create tasks
        print("5. Creating Tasks...")
        print("-" * 50)
        task1 = client.create_task(
            project_id=project_id,
            title="Setup project",
            description="Initialize the project structure",
            priority="high"
        )
        task2 = client.create_task(
            project_id=project_id,
            title="Create database schema",
            description="Design and create database tables",
            priority="high"
        )
        print()
        
        # 6. Get dashboard stats
        print("6. Getting Dashboard Stats...")
        print("-" * 50)
        stats = client.get_dashboard_stats()
        print(json.dumps(stats, indent=2))
        print()
        
        print("=" * 50)
        print("✓ All tests completed successfully!")
        print("=" * 50)
        
    except Exception as e:
        print(f"✗ Error: {e}")
    finally:
        client.close()


if __name__ == "__main__":
    main()
