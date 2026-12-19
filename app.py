from flask import Flask

app = Flask(__name__)

@app.get('/')
def home():
	return "This is the best  flask app to be automatically using pipeline deployed after every 10 minutes part by part and automated by jenkins"

if __name__=='__main__':
	app.run('0.0.0.0',port=5500)
