echo "verificando banco de dados"

echo "aplicando as migrações no banco de dados"

python manage.py migrate

echo "iniciando servidor Python"

exec "$@"