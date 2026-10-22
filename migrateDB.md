## Database Migration: `.21` → `.180`

### 1. On source server `.21`

```
cd /home/admin/UniversityERP/dumps
```

Back up the existing dump file:

```
cp university_erp.dump university_erp.dump.bak
```

Create a fresh dump from the live database:

```
docker exec erp-postgres pg_dump -U erp_user -d university_erp -Fc > university_erp.dump
```

### 2. Copy the dump to destination `.180`

Run on `.21`:

```
scp /home/admin/UniversityERP/dumps/university_erp.dump admin@192.168.1.180:/home/admin/UniversityERP/dumps/
```

### 3. On destination server `.180`

Back up its existing database:

```
cd /home/admin/UniversityERP
docker exec erp-postgres pg_dump -U erp_user -d university_erp -Fc > dumps/university_erp_before_restore.dump
```

Stop applications connected to the database, including the API:

```
pm2 stop core-api
docker stop erp-cbe-engine erp-notification-worker erp-cert-generator
```

### 4. Drop and recreate the destination database

```
docker exec -it erp-postgres psql -U erp_user -d postgres
```

Execute inside PostgreSQL:

```
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE datname = 'university_erp'
AND pid <> pg_backend_pid();

DROP DATABASE university_erp;
CREATE DATABASE university_erp OWNER erp_user;
\q
```

### 5. Restore the dump on `.180`

```
docker exec -i erp-postgres pg_restore -U erp_user -d university_erp --no-owner --no-privileges < /home/admin/UniversityERP/dumps/university_erp.dump
```

### 6. Verify and restart

```
docker exec -it erp-postgres psql -U erp_user -d university_erp -c '\dt'
```

Check Prisma migration status and resolve any migration-history differences before restarting the application.

```
cd /home/admin/UniversityERP/apps/core-api
set -a
source ../../.env
set +a
npx prisma migrate status
npx prisma generate
pm2 restart core-api
pm2 logs core-api --lines 50
```

If the API starts successfully:

```
docker start erp-cbe-engine erp-notification-worker erp-cert-generator
```

Keep the original database on `.21` unchanged until the restored application on `.180` has been verified.
