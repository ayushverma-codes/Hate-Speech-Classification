def combine_python_files(file_paths, output_file):
    with open(output_file, 'w', encoding='utf-8') as out_f:
        for file_path in file_paths:
            out_f.write(f"//{file_path}\n")
            with open(file_path, 'r', encoding='utf-8') as f:
                out_f.write(f.read())
            out_f.write("\n\n")  # extra spacing between files

# Example usage:
py_files = [r'D:\Projects\Hate Speech Classification\components\model_evaluation.py', r'D:\Projects\Hate Speech Classification\components\model_trainer.py', r'D:\Projects\Hate Speech Classification\ml\model.py', r'D:\Projects\Hate Speech Classification\components\model_trainer.py', r'D:\Projects\Hate Speech Classification\template.sh', r'D:\Projects\Hate Speech Classification\components\data_transformation.py', r'D:\Projects\Hate Speech Classification\components\data_ingestion.py', r'D:\Projects\Hate Speech Classification\constants\__init__.py', r'D:\Projects\Hate Speech Classification\entity\artifact_entity.py', r'D:\Projects\Hate Speech Classification\entity\config_entity.py', r'D:\Projects\Hate Speech Classification\pipelines\prediction_pipeline.py']  # your list of python files
combine_python_files(py_files, 'combined_code.txt')
