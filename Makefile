run:
	uvicorn app.main:app --reload

db-init:
	python -c "from app.db.init_db import init_db; init_db()"