CREATE TABLE Log_Fallos_Software (
    id_fallo     INT IDENTITY(1,1) PRIMARY KEY,
    inicio_fallo          DATETIME NOT NULL,
    restauracion_servicio DATETIME NOT NULL,
    causa_raiz            VARCHAR(100)
);

INSERT INTO Log_Fallos_Software (inicio_fallo, restauracion_servicio, causa_raiz)
VALUES
    ('2024-05-01 08:00', '2024-05-01 08:45', 'Desbordamiento de memoria'),
    ('2024-05-05 14:20', '2024-05-05 14:50', 'Error de red (Timeout)'),
    ('2024-05-12 22:10', '2024-05-13 01:30', 'Fallo en script de migración'),
    ('2024-05-20 10:00', '2024-05-20 10:15', 'Error de configuración');

SELECT
    AVG(DATEDIFF(minute, inicio_fallo, restauracion_servicio))                          AS MTTR_Minutos,
    (720 - SUM(DATEDIFF(hour, inicio_fallo, restauracion_servicio))) / COUNT(*)         AS MTTF_Horas,
    ((720.0 - SUM(DATEDIFF(hour, inicio_fallo, restauracion_servicio))) / 720.0) * 100  AS Porcentaje_Disponibilidad
FROM Log_Fallos_Software;