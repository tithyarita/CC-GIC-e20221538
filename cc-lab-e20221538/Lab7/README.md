# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name:** Neth Tithyarita
- **Student ID:** e20221538
- **Learner Lab user name:** [Enter your AWS Academy Learner Lab username]
- **Date completed:** 18 December 2026

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

The `Fruits` table was created in DynamoDB with the following primary key:

- Partition key: `Name` (String)
- Sort key: `Color` (String)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

The table was populated with the following sample items:

- Apple / Red / Sweet
- Apple / Green / Sour
- Lemon / Yellow / Sour

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

Created a REST API named `FruitsAPI` with these resources and methods:

- `POST /fruit` — adds a new fruit item.
- `GET /fruit/{name}` — retrieves a fruit using its name and color.

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

The GET mapping template converts the API request parameters into the JSON structure required by DynamoDB's `GetItem` operation.

## 5. POST /fruit

![POST request](images/05-post-request.png)

The POST method sends fruit information to DynamoDB using the `PutItem` operation.

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

The GET method retrieves a fruit item from DynamoDB using its `Name` and `Color` values.

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

The API was deployed to the `v1` stage. The Invoke URL can be used to access the deployed API.

---

## Scripts

- [populate_table.py](populate_table.py) — inserts sample fruit items into DynamoDB.
- [get_fruit.py](get_fruit.py) — sends a GET request to retrieve a fruit.
- [add_fruit.py](add_fruit.py) — sends a POST request to add a fruit.

---

## Questions

### 1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

DynamoDB accepts these two items because the table uses a composite primary key consisting of a partition key (`Name`) and a sort key (`Color`). The combination of both attributes must be unique. Although both items have the same `Name` (`Apple`), they have different `Color` values (`Red` and `Green`), so they are considered two separate items.

### 2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

The API Gateway GET method uses HTTP GET to receive a request from the client. However, when communicating with DynamoDB, API Gateway uses an HTTP POST request because DynamoDB operations such as `GetItem` are called through POST requests to the DynamoDB service endpoint. The operation is specified in the request headers.

### 3. What does a mapping template do? Use your GET template as the example: where does each value come from?

A mapping template transforms the incoming API request into the JSON format expected by the backend service.

In the GET mapping template:

- `TableName` is the name of the DynamoDB table, which is `Fruits`.
- `Name` comes from the `{name}` path parameter in the API URL.
- `Color` comes from the `color` query string parameter.

For example, when the client requests `/fruit/Apple?color=Red`, the mapping template creates a DynamoDB request containing the table name `Fruits`, the fruit name `Apple`, and the color `Red`.

### 4. What happened when you called `GET /fruit/Apple` without the `color` parameter? Why?

The request could not retrieve the expected fruit item because the `color` query parameter was missing. DynamoDB requires both the partition key (`Name`) and sort key (`Color`) to identify an item using `GetItem`. Without the color value, the complete primary key is unavailable.

### 5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

**Advantage:** It reduces infrastructure complexity because there is no need to create, deploy, or maintain a separate server or Lambda function. API Gateway can communicate directly with DynamoDB.

**Limit:** The integration has less flexibility for complex business logic, data processing, and validation compared with using a backend application or Lambda function.

---

## Problems and how I solved them

During API Gateway configuration, I encountered an invalid mapping expression error when configuring the GET method.

I checked the resource path parameter and the Method Request configuration to ensure that the `name` path parameter was declared before mapping it in the Integration Request.

## AI note

I used ChatGPT to understand the API Gateway and DynamoDB integration and troubleshoot the mapping expression error. I checked the suggested configuration against the API Gateway settings and lab requirements.

---

## Clean up

- [ ] `FruitsAPI` deleted.
- [ ] `Fruits` table deleted.

**Note:** Complete the cleanup only after taking all required screenshots and confirming that your submission files are saved in GitHub.