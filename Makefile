.PHONY: install test api gui docker frontend e2e ci clean

install:
	pip install -r requirements.txt
	cd frontend && npm install

test:
	pytest -v

api:
	python -m paycheck.api.app

gui:
	python -m paycheck.gui

docker:
	docker compose up --build

frontend:
	cd frontend && npm start

e2e:
	cd frontend && npx cypress run

ci: test e2e

clean:
	rm -rf .pytest_cache __pycache__ paycheck/__pycache__ tests/__pycache__
	rm -rf frontend/node_modules frontend/dist
