---
source_url: "https://docs.enlightcloud.com/latest/api/Feedback_Service/"
title: "Feedback ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:26.215912+00:00"
---

# Feedback ServiceÂ¶

### Get Feedbacks ListÂ¶

**Method: GET**

> 
>     {{feedback_service_url}}/feedbacks
>     
> 
> **Query Params**

Param | value  
---|---  
search_text | demo  
limit | 2  
offset | 1  
project_id | 8e672723-ea20-4699-a6dd-8e62a9c30b9d  
status | Approved  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "feedback list fetched successfully.",
        "data": {
            "records": [
                {
                    "id": "a23364ed-bee2-45e6-99df-25e3227590e4",
                    "project": "System",
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "user": "wafadmin",
                    "user_id": "ec496472-bca3-11eb-adc9-76cc30216405",
                    "improvement_suggestion": "I really like the new interface; it's much easier to use. However, I've found that the 'save' button sometimes becomes unresponsive and requires a manual refresh.",
                    "admin_comments": "",
                    "attachment_url": null,
                    "ratings": [
                        {
                            "question_key": "recommendation",
                            "question_text": "How likely are you to recommend Enlight360Â° to others?",
                            "rating": 3
                        },
                        {
                            "question_key": "satisfaction",
                            "question_text": "How satisfied are you with your overall experience?",
                            "rating": 5
                        },
                        {
                            "question_key": "ease_of_use",
                            "question_text": "How easy is it to use the Enlight360Â° portal for your daily tasks?",
                            "rating": 6
                        }
                    ],
                    "source_url": "https://demo.enlightcloud.com/enlight/vm",
                    "status": "Pending",
                    "created_at": "2025-10-31T12:59:39"
                }
            ],
            "total_records": 1,
            "page_per_records": 1,
            "status_counts": [
                {
                    "status": "Pending",
                    "count": 1
                },
                {
                    "status": "Approved",
                    "count": 0
                },
                {
                    "status": "Rejected",
                    "count": 0
                }
            ]
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "feedback list fetched successfully.",
        "data": {
            "records": [
                {
                    "id": "2552d46a-853d-400c-a8a4-29230455fe54",
                    "project": "Admin",
                    "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                    "user": "admin",
                    "user_id": "7117a498-41c3-11ea-9e9a-0242ac110003",
                    "improvement_suggestion": "The new dashboard is a major improvement. I particularly like how the \"quick links\" are now a permanent feature, making it much faster to navigate to my most-used sections.",
                    "admin_comments": "Approved...",
                    "attachment_url": null,
                    "ratings": [
                        {
                            "question_key": "recommendation",
                            "question_text": "How likely are you to recommend Enlight360Â° to others?",
                            "rating": 5
                        },
                        {
                            "question_key": "satisfaction",
                            "question_text": "How satisfied are you with your overall experience?",
                            "rating": 5
                        },
                        {
                            "question_key": "ease_of_use",
                            "question_text": "How easy is it to use the Enlight360Â° portal for your daily tasks?",
                            "rating": 5
                        }
                    ],
                    "source_url": "https://172.16.22.78/enlight/feedback",
                    "status": "Approved",
                    "created_at": "2025-10-31T13:02:05"
                }
            ],
            "total_records": 1,
            "page_per_records": 1,
            "status_counts": [
                {
                    "status": "Pending",
                    "count": 1
                },
                {
                    "status": "Approved",
                    "count": 1
                },
                {
                    "status": "Rejected",
                    "count": 0
                }
            ]
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Feedback details fetched successfully.",
        "data": [
            {
                "id": "a23364ed-bee2-45e6-99df-25e3227590e4",
                "project": "System",
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "user": "wafadmin",
                "user_id": "ec496472-bca3-11eb-adc9-76cc30216405",
                "improvement_suggestion": "I really like the new interface; it's much easier to use. However, I've found that the 'save' button sometimes becomes unresponsive and requires a manual refresh.",
                "admin_comments": "",
                "attachment_url": null,
                "ratings": [
                    {
                        "question_key": "recommendation",
                        "question_text": "How likely are you to recommend Enlight360Â° to others?",
                        "rating": 3
                    },
                    {
                        "question_key": "satisfaction",
                        "question_text": "How satisfied are you with your overall experience?",
                        "rating": 5
                    },
                    {
                        "question_key": "ease_of_use",
                        "question_text": "How easy is it to use the Enlight360Â° portal for your daily tasks?",
                        "rating": 6
                    }
                ],
                "source_url": "https://demo.enlightcloud.com/enlight/vm",
                "status": "Pending",
                "created_at": "2025-10-31T12:59:39"
            }
        ]
    }
    

### Get Feedback AttachmentÂ¶

**Method: GET**

> 
>     {{feedback_service_url}}/feedbacks/e675a916-c11f-4bc8-a4ec-f97d53e0dd50/attachment
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 404,
        "message": "No attachment found."
    }
    

### Create FeedbackÂ¶

**Method: POST**

> 
>     {{feedback_service_url}}/feedbacks
>     
> 
> **Headers**

Content-Type | Value  
---|---  
|   
  
**Body formdata**

Param | value | Type  
---|---|---  
ratings | `[{"question_key": "recommendation", "rating": 3}, {"question_key": "satisfaction", "rating": 5}, {"question_key": "ease_of_use", "rating": 6}` | text  
improvement_suggestion | I really like the new interface; it's much easier to use. However, I've found that the 'save' button sometimes becomes unresponsive and requires a manual refresh. | text  
attachment | /home/shadabkhan16/test.txt | file  
source_url | https://demo.enlightcloud.com/enlight/vm | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Feedback submitted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 400,
        "message": {
            "attachment": [
                "Only PNG, JPG, and JPEG files are allowed."
            ],
            "ratings": [
                "This field is required."
            ]
        }
    }
    

### Update FeedbackÂ¶

**Method: PATCH**

> 
>     {{feedback_service_url}}/feedbacks/8e672723-ea20-4699-a6dd-8e62a9c30b9d
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
admin_comments | Approved ! | text  
status | Approved | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Feedback updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Feedback id is required"
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 400,
        "message": {
            "status": [
                "This field is required."
            ],
            "admin_comments": [
                "This field is required."
            ]
        }
    }
    

### Get Questions ListÂ¶

**Method: GET**

> 
>     {{feedback_service_url}}/questions
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Questions list fetched successfully.",
        "data": [
            {
                "id": "a7d49b23-4b99-453a-9351-704608a94b66",
                "key": "recommendation",
                "question_text": "How likely are you to recommend Enlight360Â° to others?",
                "metadata": {
                    "required": true,
                    "max_label": "Very likely",
                    "min_label": "Not likely",
                    "max_rating": 6
                }
            },
            {
                "id": "dc4df3d5-10aa-47ea-bc00-e426fe13060d",
                "key": "satisfaction",
                "question_text": "How satisfied are you with your overall experience?",
                "metadata": {
                    "required": true,
                    "max_label": "Very satisfied",
                    "min_label": "Not satisfied",
                    "max_rating": 6
                }
            },
            {
                "id": "bd970ade-c37f-4f5f-a6f2-7a37dcaa6b38",
                "key": "ease_of_use",
                "question_text": "How easy is it to use the Enlight360Â° portal for your daily tasks?",
                "metadata": {
                    "required": true,
                    "max_label": "Very easy",
                    "min_label": "Very difficult",
                    "max_rating": 6
                }
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Question fetched successfully.",
        "data": {
            "id": "a7d49b23-4b99-453a-9351-704608a94b66",
            "key": "recommendation",
            "question_text": "How likely are you to recommend Enlight360Â° to others?",
            "metadata": {
                "required": true,
                "max_label": "Very likely",
                "min_label": "Not likely",
                "max_rating": 6
            }
        }
    }
    
