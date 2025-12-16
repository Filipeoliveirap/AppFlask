# AppFlask
Projeto da disciplina de Programação para Web II

# Docker Command 

```bash docker run -d \ 
--name postgres_db \ 
-e POSTGRES_DB=censoescolar \ 
-e POSTGRES_USER=filipe \ 
-e POSTGRES_PASSWORD=123456 \ 
-p 5433:5432 \ 
-v postgres_data:/var/lib/postgresql/data \ 
postgres:16 

```
