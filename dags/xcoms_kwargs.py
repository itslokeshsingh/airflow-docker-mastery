from airflow.sdk import dag, task


@dag(
        dag_id = "xcoms_dag_manual",

)
def xcoms_dag_manual():

    @task.python
    def first_task(**kwargs):

        # extracting ti from kwargs to push xcom manually
        ti =  kwargs['ti']

        print("extracting data... this is first data ")
        fetched_data = {"data" : [1,2,3,4,5]}
        ti.xcom_push(key = 'return_result' , value = fetched_data)
        
        

    @task.python
    def second_task(**kwargs):
        ti =  kwargs['ti']
        #pulling xcoms pushed by the first task 
        fetched_data = ti.xcom_pull(task_ids='first_task', key = 'return_result')['data']
        print("transforming data... this is the second task ")
        transformed_data = fetched_data*2
        transformed_data_dict = {
            "trans_data": transformed_data
        }
        ti.xcom_push(key = 'return_result', value = transformed_data_dict)
    

    @task.python
    def third_task(**kwargs):
        ti = kwargs['ti']
        load_data = ti.xcom_pull(task_ids='second_task', key = 'return_result')
        return load_data
        

    
   
    # defining task dependencies
    first = first_task()
    second = second_task()
    third = third_task()

    

    first >> second >> third
   
#instantiating the DAG
xcoms_dag_manual()
            
            
