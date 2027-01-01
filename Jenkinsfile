pipeline {
    agent any

    triggers {
        githubPush()
        pollSCM('* * * * *')
    }

    stages {
        stage('Build') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/python -m py_compile app.py
                '''
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python -m unittest test_app.py'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t phanindrapruthvik/flask-app:latest .'
            }
        }

        stage('Docker Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: '26ca407c-b64d-4dab-9514-ac1e4bde291f', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    sh '''
                        echo "$PASS" | docker login -u "$USER" --password-stdin
                        docker push phanindrapruthvik/flask-app:latest
                        docker logout
                    '''
                }
            }
        }
    }
}
