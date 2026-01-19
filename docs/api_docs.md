# MoMo SMS API Documentation

## Authentication
- Basic Auth required
- Example: Authorization: Basic YWRtaW46cGFzc3dvcmQ= (admin:password)

### GET /transactions
- List all transactions
- Response Example: JSON list of transactions

### GET /transactions/{id}
- Retrieve transaction by ID
- Response Example: JSON object
- Error 404 if not found

### POST /transactions
- Add new transaction
- Request Example: JSON object
- Response: 201 Created

### PUT /transactions/{id}
- Update transaction by ID
- Request/Response: JSON object
- Error 404 if not found

### DELETE /transactions/{id}
- Delete transaction by ID
- Response Example: {"message": "Deleted"}
- Error 404 if not found