pipeline {
    agent any
    environment {
        IMAGE = "requests-app:${BUILD_NUMBER}"
        CONTAINER = 'requests-app-ci'
    }
    options { timestamps() }
    stages {
        stage('Получение кода') {
            steps {
                checkout scm
                sh 'git log -1 --oneline'
            }
        }
        stage('Сборка образа') {
            steps {
                sh 'docker build --tag "$IMAGE" .'
            }
        }
        stage('Тесты') {
            steps {
                sh 'docker run --rm "$IMAGE" python -m unittest -v'
            }
        }
        stage('Запуск контейнера') {
            steps {
                sh '''
                    docker rm --force "$CONTAINER" || true
                    docker run --detach --name "$CONTAINER" --publish 8000:8000 "$IMAGE"
                    for i in $(seq 1 15); do
                        docker exec "$CONTAINER" python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:8000/health').read())" && exit 0
                        sleep 2
                    done
                    docker logs "$CONTAINER"
                    exit 1
                '''
            }
        }
    }
}
