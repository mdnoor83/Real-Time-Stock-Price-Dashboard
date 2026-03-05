.PHONY: doctor test run

doctor:
	python scripts/doctor.py

test:
	pytest -q

run:
	python app.py
