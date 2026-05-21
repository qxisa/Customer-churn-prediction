TELECOM CUSTOMER CHRUN PREDICTION SYSTEM

Please be mindful of the requirements below to set this tool up. 

1. this was meant to be built and compatible with linux on ubuntu
2. you MUST have the hypervisor enabled in your bios
3. ensure you have all required system permissions and avoid running all on root for the sake of your system
4. ensure you have docker already setup and tested in your system

MOST IMPORTANTLY 
NEVER EVER shut down your machine before you stop docker and minikube

in your terminal type: 

  minikube stop
  
  docker ps

your system may fail to boot specially nvme users

__________________________________

How to install it locally: 

1. clone the repo to your directory
2. alter the files such as the Dockerfile to include the correct directory 
3. start the terminal in the directory
4. run the requirements file
5. run the .sh files for automated mounting to escape the headache of doing it yourself.
6. follow the steps in the deploy.sh
7. once its run on local host in browser change the hyperlink to end with /docs
8. ensure after running you kill the docker and minikube processes safely
