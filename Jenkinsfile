pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                // 1. Вилучення коду з репозиторію
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                // 2. Встановлення залежностей проєкту
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                // 3. Запуск автотестів із формуванням звіту для Jenkins
                sh '''
                    . venv/bin/activate
                    pytest lesson_31.1/ --junitxml=results.xml
                '''
            }
        }

        stage('Publish Test Results') {
            steps {
                // 4. Збір результатів тестування та їх публікація у Jenkins
                junit 'results.xml'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: '*.xml'
            mail to: 'marjanakovalisko@gmail.com',
                 subject: "Jenkins Build ${currentBuild.currentResult}: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                 body: "Статус збірки: ${currentBuild.currentResult}\nДеталі: ${env.BUILD_URL}"
        }
    }
}