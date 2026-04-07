# Simple backup script
BACKUP_DIR="./backup"
mkdir -p $BACKUP_DIR
cp *.py $BACKUP_DIR/
echo 'Backup completed at $(date)'
