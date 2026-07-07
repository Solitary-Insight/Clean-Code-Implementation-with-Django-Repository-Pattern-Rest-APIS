<!-- INFO : ABOUT  -->
# Django Todo API

A RESTful Todo API built with Django and MySQL.

## Objectives

* Learn Django backend development
* Practice Clean Architecture
* Build REST APIs with JWT Authentication
* Perform CRUD operations using Django REST Framework


<!-- INFO SETUP GUIDE :  -->

  
    ## After Clonning the Git Repository
<!-- ENVIRONMENT SETTING   -->
# 1 - Create a virtual envioronemnt for python to keep all required dependencies on one place 
    python -m venv .django-env
# 2 - Activate this virtual requirement
    On linux : 
    source .django-env/bin/activate
    On Windows 
    .django-env\Scripts\activate 

<!-- INSTALL DEPENDENCIES   -->
# 3 - Install all required python libraries for the project
    pip install -r requirement.txt


<!-- SETTING UP MYSQL DATABASE   -->

# 4 - Make sure you have mysql running in your Machine. This project is based on mysql-mariadb.

# 5 - Create Database and user for the project and grant all permission to that user 
    open terminal or query section  and run following queries

    CREATE DATABASE <DATABASE_NAME>
    CREATE USER '<DB_USERNAME>'@'localhost IDENTIFIED BY '<DB_PASSWORD>' 
    GRANT ALL PRIVILEGES ON <DB_USERNAME>.*   to  '<DB_USERNAME>'@'localhost'
    FLUSH PRIVILEGES;
# 6  Environment Variables

      Create a `.env` file in the project root (same directory as  `manage.py`) and add the following configuration:

      ```env
      DEBUG="False"

      SECRET_KEY="YOUR_DJANGO_SECRET_KEY"
      JWT_TOKEN_SECRET="YOUR_JWT_SECRET"

      MYSQL_DATABASE="YOUR_DATABASE_NAME"
      MYSQL_USER="YOUR_DATABASE_USER"
      MYSQL_PASSWORD="YOUR_DATABASE_PASSWORD"
      MYSQL_HOST="localhost"
      MYSQL_PORT="3306"
      ```
# 7 - In Project in config/setting.py add following lines 
    DATABASES = {
            'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': '<DATABASE_NAME>',
            'USER': 'DB_USERNAME',
            'PASSWORD': 'DB_PASSWORD',
            'HOST': 'localhost', //  if running db is local
            'PORT': '3306',  // make sure your mysql service/deamon runs on this port 
        }
    }


# 8 - Apply Migrations :
    python manage.py migrate
    it will synchronize your database with required tables and schemas .
    it should look like this :
        Applying accounts.0001_initial... OK
        Applying contenttypes.0001_initial... OK
        Applying auth.0001_initial... OK
        Applying admin.0001_initial... OK
       

# 9 - ## Fixtures (Optional)

    Fixtures are used to load predefined data into the database. They are useful for development, testing, or providing default     application data.
    ### Load Fixtures
   
    ### Folder Structure

      ```
      accounts/
      └── fixtures/
          └── users.json      

      todos/
      └── fixtures/
          └── todos.json
      ```
    Load a fixture into the database:
    ```bash
    python manage.py loaddata accounts/fixtures/users.json
    ```
    ```bash
    python manage.py loaddata todos/fixtures/todos.json
    ```


# 10 - Check Project
    On terminal run command :
    python manage.py  check
    it should give message : System check identified no issues (0 silenced).
    if it doesn't There must be something wrong while execution of earlier steps




# 11 - Run Project
    On terminal run command :
    python manage.py  runserver <PORT_NO:OPTIONAL DEFAULT=8000>' 
    GIVE PORT NUMBER OR JUST Run :
    python manage.py  runserver
    check on  'http://localhost:8000/admin/login/?next=/admin/'
    it should given login page for admin like 
    ![Login Page for Admin](resources/image.png)

# 12 API Testing Guide (Postman)

## 1. Sign Up

**POST** `http://localhost:8000/account/signup`

### Request Body

```json
{
  "email": "john@example.com",
  "password": "123456",
  "username": "Solitary"
}
```

### Response

```json
{
  "id": 1,
  "user_name": "Solitary",
  "email": "john@example.com",
  "created_at": "2026-07-06T08:46:39.796521Z"
}
```

---

## 2. Login

**POST** `http://localhost:8000/account/login`

### Request Body

```json
{
  "email": "john@example.com",
  "password": "123456"
}
```

### Response

```json
{
  "user": {
    "id": 1,
    "user_name": "Solitary",
    "email": "john@example.com",
    "created_at": "2026-07-06T08:46:39.796521Z",
    "token": "<AUTH_TOKEN>"
  }
}
```

Save the returned `token`.

---

## Authorization

For all `/todos` endpoints, add the following header:

```
Authorization: <AUTH_TOKEN>
```

---

# Todo Endpoints

## Get All Todos

**GET** `http://localhost:8000/todos`

### Response

```json
[
  {
    "id": 1,
    "title": "Example Title",
    "description": "Example Description",
    "user": 1,
    "created_at": "2026-07-06T08:52:52.795201Z",
    "updated_at": "2026-07-06T08:52:52.795310Z"
  },
  {
    "id": 2,
    "title": "Example Title Edit",
    "description": "Example Description 2",
    "user": 1,
    "created_at": "2026-07-06T08:52:59.924605Z",
    "updated_at": "2026-07-06T08:55:29.831410Z"
  }
]
```

---

## Get Todo by ID
**GET** `http://localhost:8000/todos/<id>`
Example:
GET /todos/1
### Response
```json
{
  "id": 1,
  "title": "Example Title",
  "description": "Example Description",
  "user": 1,
  "created_at": "2026-07-06T08:52:52.795201Z",
  "updated_at": "2026-07-06T08:52:52.795310Z"
}
```

---
## Create Todo
**POST** `http://localhost:8000/todos`
### Request Body
{
  "title": "Example Title 2",
  "description": "Example Description 2"
}
```

---
### Response
```json
{
  "id": 2,
  "title": "Example Title 2",
  "description": "Example Description 2",
  "user": 1,
  "created_at": "2026-07-06T08:52:59.924605Z",
  "updated_at": "2026-07-06T08:52:59.924665Z"
}
```

---

## Update Todo
**PUT** `http://localhost:8000/todos/<id>`
Example:

PUT /todos/2
### Request Body
```json
{
  "title": "Example Title Edit",
  "description": "Example Description 2"
}
```

---
### Response
```json
{
  "id": 2,
  "title": "Example Title Edit",
  "description": "Example Description 2",
  "user": 1,
  "created_at": "2026-07-06T08:52:59.924605Z",
  "updated_at": "2026-07-06T08:55:29.831410Z"
}
```

---
## Delete Todo

**DELETE** `http://localhost:8000/todos/<id>`
Example:
DELETE /todos/1
### Response
```json
{
  "message": "Todo deleted successfully"
}

```

---
