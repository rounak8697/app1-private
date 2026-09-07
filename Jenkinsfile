pipeline {
  agent any
  environment {
      REPO = 'app1-flask'
      TAG = "${BUILD_NUMBER}"
      PORT = '5001'
  }

  stages {
    stage('Build') {
      steps {
        sh "docker build -t ${REPO}:${TAG} ."
      }
    }

    stage('Deploy') {
      steps {
        sh "docker rm -f ${REPO} || true"
        sh "docker run -d -p ${PORT}:${PORT} --name ${REPO} ${REPO}:${TAG}"
      }
    }
  }
}