@Library('my-first-lib@main') _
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