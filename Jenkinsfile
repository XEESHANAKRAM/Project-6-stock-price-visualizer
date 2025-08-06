pipeline{
    agent any
    stages{
        stage("github"){
            steps{
                
            }
        }
        stage('Build dccker image')
        {
            step{
                sh 'docker built -t stock-price .'
            }
        }
        stage('container run')
        {
            step{
                sh 'docker run -d -p 8000:8000 stock-price .'
            }
        }
    }
    post{
        always{
            echo "========always========"
        }
        success{
            echo "========pipeline executed successfully ========"
        }
        failure{
            echo "========pipeline execution failed========"
        }
    }
}