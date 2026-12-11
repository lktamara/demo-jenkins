pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Install') {
            steps {
                sh 'pip install --break-system-packages -r requirements.txt'
            }
        }
        stage('Tests') {
            steps {
                sh 'pytest'
            }
        }
        stage('Analyse') {
            steps {
                sh 'python3 analyse.py'
            }
        }
        stage('Archive') {
            steps {
                archiveArtifacts artifacts: 'resultats.csv', fingerprint: true
            }
        }
    }
}
