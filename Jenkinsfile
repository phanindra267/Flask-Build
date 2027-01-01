pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv --clear .venv
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Build') {
            steps {
                sh '.venv/bin/python -m py_compile app.py test_app.py'
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python -m unittest discover -s . -p "test_*.py" -v'
            }
        }
    }

    post {
        success {
            echo 'Flask Build Pipeline completed successfully!'
        }
        failure {
            echo 'Flask Build Pipeline failed!'
        }
    }
}
