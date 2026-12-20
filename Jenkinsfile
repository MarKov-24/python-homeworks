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
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        stage('Run Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest lesson_31.1 --junitxml=report.xml
                '''
            }
        }
    }

    post {
        always {
            junit 'report.xml'

            mail to: 'marjanakovalisko@gmail.com',
                 subject: "Jenkins Build ${currentBuild.currentResult}: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                 body: "Статус збірки: ${currentBuild.currentResult}\nДеталі: ${env.BUILD_URL}"
        }
    }
}