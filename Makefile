run-notebooks:
	jupyter nbconvert --execute --to html notebooks/*.ipynb

clean:
	rm -rf src/*/__pycache__

install:
	pip install -r requirements.txt
