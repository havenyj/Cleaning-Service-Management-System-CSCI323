Python and Flask based cleaning service for : [CSIT314 Software Development Methodologies SIM S2 2025]



# Create an env

## windows 
cd <project_dir>
python -m venv env
.\env\Scripts\activate

## Mac OS 
cd <project_dir>
python3 -m venv env
source env/bin/activate

## install requirements 
python -m pip install -r requirements.txt


## how to run 

python app.py



## Git Hub

```
# to bring the code to local, clone the repository 
git clone git@github.com:GTMGRADE/cleaning_service.git

## Code commit to development branch
git status
# git add . will add all the files. add individual files if required
git add .
# change the comments based on your code 
git commit -m "Latest changes"
git push 

# to check the branch where code is pointing to 

# one time to get the branches 
git fetch origin 

# to list all the branches 
git branch 

``` 