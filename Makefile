.PHONY: install run test

install:
	python -m venv venv && source venv/bin/activate && pip install -r requirements.txt

run:
	python app/main.py

test:
	pytest
