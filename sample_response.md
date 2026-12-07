POST /api/auth/register → 201
{ "id": 1, "email": "harjeet@gmail.com" }


POST /api/auth/login → 200
{
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc5Njc1NzAyNiwiaWF0IjoxNzk2NjcwNjI2LCJqdGkiOiI5NDQ5ZmQ4YmIyMTk0Y2QwODYwNjE1Y2ZhM2VhNDFiZCIsInVzZXJfaWQiOiIyIn0.NbzcWLGmByh6h3f6VRJ9a7N_2USoJViW6X-Xu57Qfd4",
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzk2Njc0MjI2LCJpYXQiOjE3OTY2NzA2MjYsImp0aSI6IjA0OGY0ZmFhZWIxNTQ4Yjg4NDkwNjQ2MGNkNmRlYjczIiwidXNlcl9pZCI6IjIifQ.onV0oaia1V-E0K49VgoqcqJVyhAmUxXEuRJ8Bj0PuDI"
}

POST /api/properties → 201
{
    "id": 4,
    "name": "Antillia",
    "address": "Near Mumbai",
    "created_at": "2026-12-07T19:10:49.565386Z"
}

POST /api/properties/2/units (body {
    "unit_number":"12He3R",
    "monthly_rent":"1200"
}) → 201
{
    "id": 2,
    "property": 1,
    "unit_number": "12He3R",
    "monthly_rent": "1200.00",
    "status": "available",
    "created_at": "2026-12-07T19:12:01.866580Z"
}



{{url}}units?status=available→ 200
[
    {
        "id": 1,
        "property": 1,
        "unit_number": "12HeR",
        "monthly_rent": "1200.00",
        "status": "available",
        "created_at": "2026-12-07T17:39:14.934394Z"
    },
    {
        "id": 2,
        "property": 1,
        "unit_number": "12He3R",
        "monthly_rent": "1200.00",
        "status": "available",
        "created_at": "2026-12-07T19:12:01.866580Z"
    }
]


POST /api/members → 201
{
    "id": 2,
    "full_name": "harjeet",
    "email": "harjeet1@gmail.com",
    "created_at": "2026-12-07T19:14:18.192141Z"
}

POST /api/contracts (body {
    "member": "1",
    "unit": "1",
    "start_date": "2027-12-08", 
    "end_date": "2028-03-10"
}) → 201


{
    "id": 2,
    "member": 1,
    "unit": 1,
    "start_date": "2027-12-08",
    "end_date": "2028-03-10",
    "monthly_rent": "1200.00",
    "total_value": "4800.00",
    "created_at": "2026-12-07T19:15:05.194852Z"
}


POST /api/contracts (overlapping dates, same unit) → 400
{
    "unit": [
        "This unit is already booked for overlapping dates."
    ]
}


GET /api/contracts?active=false → 200


[
    {
        "id": 1,
        "member": 1,
        "unit": 1,
        "start_date": "2026-12-08",
        "end_date": "2027-03-10",
        "monthly_rent": "1200.00",
        "total_value": "4800.00",
        "created_at": "2026-12-07T19:02:44.668586Z"
    },
    {
        "id": 2,
        "member": 1,
        "unit": 1,
        "start_date": "2027-12-08",
        "end_date": "2028-03-10",
        "monthly_rent": "1200.00",
        "total_value": "4800.00",
        "created_at": "2026-12-07T19:15:05.194852Z"
    }
]

Any protected endpoint with no token → 401


{ "detail": "Authentication credentials were not provided." }