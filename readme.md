# Criar ambiente virtual

``` python -m venv venv ```

## Ativar o ambiente virtual

```  .\venv\Scripts\activate ```

## Instalar o Django

``` pip install django```

## Criar o arquivo de dependências

``` pip freeze requirements.txt ```
ou
``` pip install -r requirements.txt ``` para instalar dependências de um arquivo de requisitos já existente

## Criar o projeto Django

``` django-admin startproject core .```

## Rodar a aplicação

``` python manage.py runserver``` 

## Criar tabelas do banco relacionadas a aplicação inicial

``` python manage.py migrate ```  

## Criar um super usuário para acessar o Django Admin

```python manage.py createsuperuser```