"""
Simple test script to verify the API endpoints work correctly.
Run this after starting the FastAPI server with: uvicorn main:app --reload
"""
import requests
import json

BASE_URL = "http://localhost:8000/api/executions"


def test_api():
    print("Testing Execution API...")
    print("-" * 50)

    # Test 1: Create an execution
    print("\n1. Creating a new execution...")
    new_execution = {
        "name": "Test Execution 1",
        "status": "pending",
        "description": "This is a test execution"
    }
    response = requests.post(BASE_URL, json=new_execution)
    if response.status_code == 201:
        created = response.json()
        print(f"✓ Created execution with ID: {created['id']}")
        execution_id = created['id']
    else:
        print(f"✗ Failed to create execution: {response.status_code}")
        return

    # Test 2: Get all executions
    print("\n2. Getting all executions...")
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        executions = response.json()
        print(f"✓ Found {len(executions)} execution(s)")
    else:
        print(f"✗ Failed to get executions: {response.status_code}")

    # Test 3: Get specific execution
    print(f"\n3. Getting execution with ID {execution_id}...")
    response = requests.get(f"{BASE_URL}/{execution_id}")
    if response.status_code == 200:
        execution = response.json()
        print(f"✓ Retrieved execution: {execution['name']}")
    else:
        print(f"✗ Failed to get execution: {response.status_code}")

    # Test 4: Update execution
    print(f"\n4. Updating execution with ID {execution_id}...")
    update_data = {
        "status": "completed",
        "description": "Updated description"
    }
    response = requests.put(f"{BASE_URL}/{execution_id}", json=update_data)
    if response.status_code == 200:
        updated = response.json()
        print(f"✓ Updated execution status to: {updated['status']}")
    else:
        print(f"✗ Failed to update execution: {response.status_code}")

    # Test 5: Create another execution
    print("\n5. Creating another execution...")
    new_execution2 = {
        "name": "Test Execution 2",
        "status": "running"
    }
    response = requests.post(BASE_URL, json=new_execution2)
    if response.status_code == 201:
        created2 = response.json()
        print(f"✓ Created execution with ID: {created2['id']}")
        execution_id2 = created2['id']
    else:
        print(f"✗ Failed to create execution: {response.status_code}")
        return

    # Test 6: Get all executions again
    print("\n6. Getting all executions again...")
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        executions = response.json()
        print(f"✓ Found {len(executions)} execution(s)")
        for exe in executions:
            print(f"  - ID: {exe['id']}, Name: {exe['name']}, Status: {exe['status']}")
    else:
        print(f"✗ Failed to get executions: {response.status_code}")

    print("\n" + "-" * 50)
    print("All tests completed!")


if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("✗ Error: Could not connect to the API server.")
        print("Make sure the FastAPI server is running:")
        print("  cd backend && uvicorn main:app --reload")
    except Exception as e:
        print(f"✗ Error: {e}")
