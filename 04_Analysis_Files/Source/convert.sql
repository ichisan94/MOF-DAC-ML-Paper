SET threads=2;
SET memory_limit='1GB';
SET preserve_insertion_order=true;
CREATE VIEW source_data AS SELECT * FROM read_parquet('sorbaMOF_descriptor_data_v1.0.parquet');
COPY source_data TO 'sorbaMOF.partial.csv' (FORMAT CSV, HEADER TRUE, DELIMITER ',', COMPRESSION NONE);
CREATE VIEW exported AS SELECT * FROM read_csv('sorbaMOF.partial.csv',header=true,all_varchar=true,delim=',',quote='"',escape='"',parallel=false);
SELECT CASE WHEN (SELECT count(*) FROM source_data) = (SELECT count(*) FROM exported)
AND (SELECT list(column_name ORDER BY ordinal_position) FROM information_schema.columns WHERE table_name='source_data') =
(SELECT list(column_name ORDER BY ordinal_position) FROM information_schema.columns WHERE table_name='exported')
THEN 'Verified' ELSE error('CSV verification failed') END AS result,
(SELECT count(*) FROM source_data) AS total_rows,
(SELECT count(*) FROM information_schema.columns WHERE table_name='source_data') AS total_columns;
