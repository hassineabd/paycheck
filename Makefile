.PHONY: install test api docker

install:
	pip install -r requirements.txt

test:
	pytest

api:
	python -m paycheck.api.app

docker:
	docker compose up --build
