#!/bin/sh

curl -X POST http://127.0.0.1:5000/ponies \
  -H "Content-Type: application/json" \
  -d '{"name":"Twilight","color":"Purple","age":5}'