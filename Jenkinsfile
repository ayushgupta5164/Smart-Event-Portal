pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                url: 'https://github.com/ayushgupta5164/Smart-Event-Portal.git'
            }
        }

        stage('Verify Project') {
            steps {
                sh 'test -f index.html'
                echo 'Project Verified Successfully'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t smart-event-portal:v1 .'
            }
        }

        stage('Remove Old Container') {
            steps {
                sh 'docker rm -f smart-event-container || true'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh 'docker run -d --name smart-event-container -p 8080:80 smart-event-portal:v1'
            }
        }
    }

    post {
        success {
            echo 'Pipeline Executed Successfully'
        }

        failure {
            echo 'Pipeline Failed'
        }
    }
}