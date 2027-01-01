pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "phanindrapruthvik/flask-app"
    }

    triggers {
        githubPush()
        pollSCM('* * * * *')
    }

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

        stage('Docker Build') {
            steps {
                sh '''
                    docker --version
                    docker build -t ${DOCKER_IMAGE}:${BUILD_NUMBER} -t ${DOCKER_IMAGE}:latest .
                '''
            }
        }

        stage('Docker Push') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
                        docker push ${DOCKER_IMAGE}:${BUILD_NUMBER}
                        docker push ${DOCKER_IMAGE}:latest
                    '''
                }
            }
        }
    }

    post {
        always {
            sh 'docker logout || true'
        }
        success {
            echo 'Flask CI/CD Pipeline completed successfully!'
        }
        failure {
            echo 'Flask CI/CD Pipeline failed!'
        }
    }
}
