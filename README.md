# Scalable CRUD API 

A simple CRUD API for managing posts using Flask and MongoDB. The application is
containerized with Docker and designed to be deployed on Kubernetes with
Horizontal Pod Autoscaler (HPA), Ingress, and a MongoDB Replica Set.

---

## Tech Stack

- Python 3.14.4
- Fastapi
- MongoDB
- Docker
- Kubernetes
- AWS EKS/Kubernetes cluster

---

## Setup and Installation

Follow these steps to get the development environment up and running.

### 1. Clone the repository

```bash
git clone https://github.com/mai-efat/Scalable-Backend-with-Kubernetes-.git

```

### Step 2:Setup Virtual Environment
```bash
python -m venv venv
```
# Activate environment
# On Windows:
```bash
venv\Scripts\activate
```
# On macOS/Linux:
```bash
source venv/bin/activate
```
### Step 3 Install Dependencies
```bash
pip install -r requirements.txt
```
Before you begin, ensure you have installed and configured:
* [AWS CLI](https://aws.amazon.com/cli/) (Configured with appropriate IAM permissions using `aws configure`)
* [eksctl](https://eksctl.io/introduction/installation/) (The official CLI for Amazon EKS)
* [kubectl](https://kubernetes.io/docs/tasks/tools/) (Kubernetes cluster CLI)

### Create Amazon EKS Cluster
Create a new EKS cluster using `eksctl`. This command will automatically set up the VPC, subnets, security groups, and worker nodes.
```bash
eksctl create cluster \
  --name api-cluster \
  --region us-east-1 \
  --nodegroup-name standard-nodes \
  --node-type t3.medium \
  --nodes 1 \
  --managed
  ```
  ### Configure kubectl
  ```bash
  aws eks update-kubeconfig --region us-east-1 --name api-cluster
  ```
  ### Verify Cluster Connection
  ```bash
  kubectl get nodes
  ```

##Deploy Application Manifests

```bash
# 1. Create isolated environment
kubectl apply -f k8s/namespace.yaml
# 2. Deploy Highly Available Database Layer
kubectl apply -f k8s/mongodb-headless-service.yaml
kubectl apply -f k8s/mongodb-statefulset.yaml
kubectl apply -f k8s/mongodb-service.yaml
# 3. Deploy Scalable Backend API Layer
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
# 4. Deploy Routing & Autoscaling Configurations
kubectl apply -f k8s/ingress.yaml
kubectl apply -f k8s/hpa.yaml
```

###Step 10 Access API Documentation

```bash
http://<INGRESS-ADDRESS>/docs
```
## API Endpoints

### Health Check

**Method:** `GET`  
**Endpoint:** `/`  
**Description:** Returns application status.
**Response**(200 OK):

```json
{
  "status": "Connected successfully to MongoDB!",
  "api": "FastAPI is running"
}
```

### Get All Posts

**Method:** `GET`  
**Endpoint:** `/posts`
**Description:** Retrieves all posts from MongoDB
**Response**(200 OK):

```json

  {
    "_id": "6829c9c0f0d2...",
    "title": "Hello",
    "content": "My first post"
  }

```

### Create Post

**Method:** `POST`
**Endpoint:** `/posts`
**Description:** Creates a new post.
**Request Body (JSON):
```json
{
  "title": "Hello",
  "content": "My first post"
}
```

**Response**(201 OK):

```json
{ 
  "_id": "6829c9c0f0d2...",
  "title": "Hello",
  "content": "My first post"
}
```

### Get Post by ID

**Method:** `GET`  
**Endpoint:** `/posts/{id}`
**Description:** Retrieves a single post by its ID.
**Response**(200 OK):

```json
{
  "_id": "6829c9c0f0d2...",
  "title": "Hello",
  "content": "My first post"
}
```

### Update Post

**Method:** `PUT` 
**Endpoint:** `/posts/{id}`  
**Description:** Updates an existing post.
**Request body**:

```json

{
  "title": "Updated Title",
  "content": "Updated Content"
}
```

**Response**:

```json
{
  "_id": "6829c9c0f0d2...", 
  "title":"Updated Title",
  "content": "Updated Content",
}
```

### Delete Post

**Method:** `DELETE` 
**Endpoint:** `/posts/{id}`  
**Description:** Deletes a post by its ID.
**Response**(200 OK):

```json

{
  "message": "Post deleted successfully"
}
```