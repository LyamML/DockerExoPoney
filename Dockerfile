FROM python:3.12.16-alpine

ENV DB_USER=application_user
ENV DB_PASS=application_secret
ENV DB_NAME=application_database
ENV DB_HOST=db
ENV DB_PORT=3306

WORKDIR /app

RUN --mount=type=bind,source=requirements.txt,target=requirements.txt pip install --no-cache-dir -r requirements.txt

COPY src/ .

RUN addgroup -S lyam && adduser -S -G lyam lyam
USER lyam

CMD ["python", "main.py"]

EXPOSE 5000