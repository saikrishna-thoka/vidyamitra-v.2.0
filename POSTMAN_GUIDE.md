# VidyāMitra - Postman Collection Guide

## Importing into Postman

1. Open Postman
2. Click "Import" in the top left
3. Select "Raw text"
4. Paste the JSON below
5. Click "Import"

## Environment Setup in Postman

Create a new Environment called "VidyāMitra Dev":

```json
{
  "baseUrl": "http://localhost:8000/api",
  "token": "",
  "userId": 1,
  "resumeId": 1,
  "quizId": 1,
  "interviewId": 1
}
```

## Collection JSON

```json
{
  "info": {
    "name": "VidyāMitra API",
    "description": "AI-Powered Career Guidance Platform",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Authentication",
      "item": [
        {
          "name": "Register User",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"email\": \"user@example.com\",\n  \"username\": \"username123\",\n  \"full_name\": \"John Doe\",\n  \"password\": \"SecurePass123\"\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/auth/register",
              "host": ["{{baseUrl}}"],
              "path": ["auth", "register"]
            }
          }
        },
        {
          "name": "Login",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"email\": \"user@example.com\",\n  \"password\": \"SecurePass123\"\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/auth/login",
              "host": ["{{baseUrl}}"],
              "path": ["auth", "login"]
            },
            "tests": "if (pm.response.code === 200) {\n    var jsonData = pm.response.json();\n    pm.environment.set(\"token\", jsonData.access_token);\n}"
          }
        },
        {
          "name": "Get Current User",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/auth/me",
              "host": ["{{baseUrl}}"],
              "path": ["auth", "me"]
            }
          }
        }
      ]
    },
    {
      "name": "Resume",
      "item": [
        {
          "name": "Upload Resume",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "body": {
              "mode": "formdata",
              "formdata": [
                {
                  "key": "file",
                  "type": "file",
                  "src": "path/to/resume.pdf"
                }
              ]
            },
            "url": {
              "raw": "{{baseUrl}}/resume/upload",
              "host": ["{{baseUrl}}"],
              "path": ["resume", "upload"]
            }
          }
        },
        {
          "name": "List Resumes",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/resume/list",
              "host": ["{{baseUrl}}"],
              "path": ["resume", "list"]
            }
          }
        },
        {
          "name": "Get Resume by ID",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/resume/{{resumeId}}",
              "host": ["{{baseUrl}}"],
              "path": ["resume", "{{resumeId}}"]
            }
          }
        },
        {
          "name": "Delete Resume",
          "request": {
            "method": "DELETE",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/resume/{{resumeId}}",
              "host": ["{{baseUrl}}"],
              "path": ["resume", "{{resumeId}}"]
            }
          }
        }
      ]
    },
    {
      "name": "Career",
      "item": [
        {
          "name": "Evaluate Skill Gap",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              },
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"target_role\": \"Senior Full-Stack Engineer\"\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/career/skill-gap",
              "host": ["{{baseUrl}}"],
              "path": ["career", "skill-gap"]
            }
          }
        },
        {
          "name": "Generate Learning Plan",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              },
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"resume_id\": {{resumeId}},\n  \"target_role\": \"Cloud Architect\"\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/career/learning-plan",
              "host": ["{{baseUrl}}"],
              "path": ["career", "learning-plan"]
            }
          }
        }
      ]
    },
    {
      "name": "Quiz",
      "item": [
        {
          "name": "Generate Quiz",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              },
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"topic\": \"Python\",\n  \"num_questions\": 5,\n  \"difficulty\": \"medium\"\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/quiz/generate",
              "host": ["{{baseUrl}}"],
              "path": ["quiz", "generate"]
            }
          }
        },
        {
          "name": "List Quizzes",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/quiz/list",
              "host": ["{{baseUrl}}"],
              "path": ["quiz", "list"]
            }
          }
        },
        {
          "name": "Get Quiz by ID",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/quiz/{{quizId}}",
              "host": ["{{baseUrl}}"],
              "path": ["quiz", "{{quizId}}"]
            }
          }
        },
        {
          "name": "Submit Quiz",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              },
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"user_answers\": {\n    \"q1\": \"a\",\n    \"q2\": \"b\",\n    \"q3\": \"c\"\n  }\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/quiz/{{quizId}}/submit",
              "host": ["{{baseUrl}}"],
              "path": ["quiz", "{{quizId}}", "submit"]
            }
          }
        },
        {
          "name": "Delete Quiz",
          "request": {
            "method": "DELETE",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/quiz/{{quizId}}",
              "host": ["{{baseUrl}}"],
              "path": ["quiz", "{{quizId}}"]
            }
          }
        }
      ]
    },
    {
      "name": "Interview",
      "item": [
        {
          "name": "Start Interview",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              },
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"position\": \"Senior Developer\",\n  \"interview_type\": \"technical\"\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/interview/start",
              "host": ["{{baseUrl}}"],
              "path": ["interview", "start"]
            }
          }
        },
        {
          "name": "Get Next Question",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/interview/{{interviewId}}/next-question",
              "host": ["{{baseUrl}}"],
              "path": ["interview", "{{interviewId}}", "next-question"]
            }
          }
        },
        {
          "name": "Submit Answer",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              },
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"question_id\": \"q1\",\n  \"answer\": \"Your detailed answer here...\"\n}"
            },
            "url": {
              "raw": "{{baseUrl}}/interview/{{interviewId}}/answer",
              "host": ["{{baseUrl}}"],
              "path": ["interview", "{{interviewId}}", "answer"]
            }
          }
        },
        {
          "name": "Submit Interview",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/interview/{{interviewId}}/submit",
              "host": ["{{baseUrl}}"],
              "path": ["interview", "{{interviewId}}", "submit"]
            }
          }
        },
        {
          "name": "List Interviews",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/interview/list",
              "host": ["{{baseUrl}}"],
              "path": ["interview", "list"]
            }
          }
        },
        {
          "name": "Get Interview by ID",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/interview/{{interviewId}}",
              "host": ["{{baseUrl}}"],
              "path": ["interview", "{{interviewId}}"]
            }
          }
        }
      ]
    },
    {
      "name": "Progress",
      "item": [
        {
          "name": "Get User Progress",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/progress/me",
              "host": ["{{baseUrl}}"],
              "path": ["progress", "me"]
            }
          }
        },
        {
          "name": "Get Dashboard Stats",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{token}}"
              }
            ],
            "url": {
              "raw": "{{baseUrl}}/progress/dashboard",
              "host": ["{{baseUrl}}"],
              "path": ["progress", "dashboard"]
            }
          }
        }
      ]
    },
    {
      "name": "Health Check",
      "request": {
        "method": "GET",
        "url": {
          "raw": "{{baseUrl}}/health",
          "host": ["{{baseUrl}}"],
          "path": ["health"]
        }
      }
    }
  ]
}
```

## Postman Testing Workflow

### 1. Initial Setup
```
1. Create Environment "VidyāMitra Dev"
2. Set baseUrl to http://localhost:8000/api
3. Import collection above
```

### 2. Authentication Flow
```
1. Click "Register User" → Send
2. Click "Login" → Send (Token auto-saved)
3. Verify token in environment
```

### 3. Resume Testing
```
1. Upload Resume
2. List Resumes
3. Get specific Resume
4. Delete Resume
```

### 4. Career Guidance Testing
```
1. Evaluate Skill Gap
2. Generate Learning Plan
```

### 5. Quiz Testing
```
1. Generate Quiz
2. List Quizzes
3. Get Quiz details
4. Submit Quiz with answers
```

### 6. Interview Testing
```
1. Start Interview
2. Get Next Question
3. Submit Answer
4. Get Next Question (repeat steps 2-3)
5. Submit Interview when done
```

### 7. Progress Testing
```
1. Get User Progress
2. Get Dashboard Stats
```

## Postman Pre-request Scripts

### Set Bearer Token (for all protected requests)
```javascript
pm.request.headers.add({
    key: 'Authorization',
    value: 'Bearer ' + pm.environment.get('token')
});
```

### Extract ID from Response
```javascript
if (pm.response.code === 200) {
    var jsonData = pm.response.json();
    pm.environment.set("resumeId", jsonData.id);
}
```

## Postman Tests

### Verify Status Code
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});
```

### Verify Response Schema
```javascript
pm.test("Response has required fields", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('id');
    pm.expect(jsonData).to.have.property('email');
});
```

## Common Postman Tips

1. **Use Variables**
   - {{baseUrl}} for API base URL
   - {{token}} for authentication token
   - {{quizId}}, {{resumeId}}, etc. for IDs

2. **Save Responses**
   - Right-click response → Save as example
   - Useful for documentation

3. **Create Test Scripts**
   - Validate response codes
   - Extract IDs automatically
   - Chain requests together

4. **Monitor Performance**
   - Note response times
   - Check for slow endpoints
   - Optimize database queries

5. **Document Workflows**
   - Use descriptions in requests
   - Add comments in body
   - Create readme in collection

---

**For more information:**
- Postman Documentation: https://learning.postman.com/
- API Reference: See API_GUIDE.md
- Backend Setup: See QUICKSTART.md
