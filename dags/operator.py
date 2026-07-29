from airflow.sdk import dag, task
from airflow.operators.bash import BashOperator

@dag(
        dag_id = "operators_dag",

)
def operators_dag():

    @task.python
    def first_task():
        print("this is the first task ")
        

    @task.python
    def second_task():
        print("this is the second task ")


    
    @task.bash
    def bash_task_modern() :
        return "echo https://airflow.apache.org/"

    bash_task_oldschool =  BashOperator(
    task_id="run_after_loop",
    bash_command="echo https://airflow.apache.org/",
    )
    
    # defining task dependencies
    first = first_task()
    second = second_task()
    bash_modern = bash_task_modern()
    bash_oldschool = bash_task_oldschool


    


    first >> second >> bash_modern >> bash_oldschool

#instantiating the DAG
operators_dag()
            
            
