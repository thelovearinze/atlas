import re
import json


def extract_terraform_resources(file_path):

    resources = []

    with open(file_path, "r") as file:

        content = file.read()

        matches = re.findall(
            r'resource\s+"([^"]+)"\s+"([^"]+)"',
            content
        )

        for resource_type, resource_name in matches:

            resources.append({
                "type": resource_type,
                "name": resource_name
            })

    return resources


terraform_resources = extract_terraform_resources(
    "terraform/main.tf"
)


with open(
    "backend/terraform_resources.json",
    "w"
) as file:

    json.dump(
        terraform_resources,
        file,
        indent=2
    )


print(
    "Terraform resources exported successfully."
)