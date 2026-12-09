
pipeline {
    agent any

    triggers{
        cron('H 2 * * *')
    }

    options{
        buildDiscarder(logRotator(
            numsToKeepStr: '10',
            artifactNumToKeepStr: '5'
        ))
    }

    environment {
        PYTHON = 'C:\\Users\\Koushik\\Desktop\\playwright_interview_Framework\\.venv\\Scripts\\python.exe'
        PLAYWRIGHT_BROWSERS_PATH = 'C:\\Users\\Koushik\\AppData\\Local\\ms-playwright'

        ENV = 'QA'

        QA_URL = 'https://www.saucedemo.com/'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
                bat '"%PYTHON%" -m playwright install'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'if not exist reports mkdir reports'
                bat '"%PYTHON%" -m pytest'
            }
        }
    }

    post {
        always {
            publishHTML(target: [
                reportName: 'Playwright HTML Report',
                reportDir: 'reports',
                reportFiles: 'login_report.html',
                keepAll: true,
                alwaysLinkToLastBuild: true,
                allowMissing: true
            ])
        }
    }
}
