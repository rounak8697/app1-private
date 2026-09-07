@Library('my-first-lib@main')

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
        buildImage()
      }
    }

    stage('Deploy') {
      steps {
          deployApp()
      }
    }
  }
}