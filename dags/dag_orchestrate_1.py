from airflow.sdk import dag, task


@dag(
        dag_id = "first_orchestrate_dag",

)
def first_orchestrate_dag():

    @task.python
    def first_task():
        print("this is the first task ")
        

    @task.python
    def second_task():
        print("this is the second task ")


    @task.python
    def third_task():
        print("this is the third task . dag complete ")

    # defining task dependencies
    first = first_task()
    second = second_task()
    third = third_task()

    first >> second >> third

#instantiating the DAG
first_orchestrate_dag()
            
            
