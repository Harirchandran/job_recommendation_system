import requests

url = 'http://127.0.0.1:8000/register/candidate/'
resume_path = r'c:\Users\harir\OneDrive\Desktop\ppp\akhila\Job_Recommendation_Project\media\resumes\Resume.pdf'

# Fetch CSRF token first
client = requests.session()
r = client.get(url)
csrftoken = client.cookies['csrftoken']

data = {
    'name': 'Script Candidate',
    'email': 'scriptcandidate@example.com',
    'username': 'scriptcandidate',
    'password': 'password123',
    'csrfmiddlewaretoken': csrftoken
}

headers = {
    'Referer': url
}

# Use context manager to properly close file handle
with open(resume_path, 'rb') as resume_file:
    files = {'resume': resume_file}
    response = client.post(url, data=data, files=files, headers=headers)

if response.status_code == 200:
    # Check if redirect or error
    if "Candidate Dashboard" in response.text or "Logout" in response.text:
         print("Registration Successful (Redirected or Dashboard loaded)")
    elif "redirect" in response.url:
         print("Registration Successful (Redirected)")
    else:
        print("Registration Response 200 (Might be error form)")
        # Check validation errors
        if "error" in response.text.lower() or "required" in response.text.lower():
            print("Validation Errors Found")
            # print(response.text) # Too long
else:
    print(f"Registration Failed: {response.status_code}")
    
# output result
print(response.url)
