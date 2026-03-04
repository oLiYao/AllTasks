# Event-driven example

Services:

- `orders`: HTTP API that publishes `OrderCreated` events to Kafka topic `orders.events`.
- `billing`: Kafka consumer that listens for `OrderCreated`, applies idempotency and publishes `PaymentCaptured`.
- `notifications`: Kafka consumer that listens for `PaymentCaptured` and publishes `EmailSent` (logs sending email).

Event format (all JSON on topic `orders.events`):

- `OrderCreated { orderId, userId, itemId, qty, ts }`
- `PaymentCaptured { orderId, amount, ts }`
- `EmailSent { orderId, to, ts }`

