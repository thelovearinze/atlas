fetch("../backend/data.json")
    .then(response => response.json())
    .then(data => {

        const vpcCount = data.nodes.filter(
            node => node.type === "VPC"
        ).length

        const subnetCount = data.nodes.filter(
            node => node.type === "Subnet"
        ).length

        const instanceCount = data.nodes.filter(
            node => node.type === "EC2Instance"
        ).length

        const securityGroupCount = data.nodes.filter(
            node => node.type === "SecurityGroup"
        ).length

        const riskCount = data.nodes.filter(
            node => node.risk === "HIGH_RISK"
        ).length

        document.getElementById(
            "vpc-count"
        ).textContent = vpcCount

        document.getElementById(
            "subnet-count"
        ).textContent = subnetCount

        document.getElementById(
            "instance-count"
        ).textContent = instanceCount

        document.getElementById(
            "security-group-count"
        ).textContent = securityGroupCount

        document.getElementById(
            "risk-count"
        ).textContent = riskCount


        function getNodeColor(node) {

            if (node.risk === "HIGH_RISK") {
                return {
                    background: "#b91c1c",
                    border: "#ef4444"
                }
            }

            const colors = {

                VPC: {
                    background: "#2563eb",
                    border: "#93c5fd"
                },

                Subnet: {
                    background: "#059669",
                    border: "#6ee7b7"
                },

                InternetGateway: {
                    background: "#dc2626",
                    border: "#fca5a5"
                },

                RouteTable: {
                    background: "#7c3aed",
                    border: "#c4b5fd"
                },

                SecurityGroup: {
                    background: "#475569",
                    border: "#94a3b8"
                },

                EC2Instance: {
                    background: "#334155",
                    border: "#94a3b8"
                }
            }

            return colors[node.type] || {
                background: "#1e293b",
                border: "#64748b"
            }
        }


        const nodes = new vis.DataSet(

            data.nodes.map(node => ({

                id: node.id,

                label: `${node.type}\n${node.id.slice(0, 10)}...`,

                title: `
                    <div style="padding:8px">
                        <strong>${node.type}</strong><br><br>
                        ${node.id}
                        <br><br>
                        Risk:
                        ${node.risk || "SECURE"}
                    </div>
                `,

                shape: "box",

                color: getNodeColor(node),

                level: node.level || 1
            }))
        )


        const edges = new vis.DataSet(

            data.relationships.map(rel => ({

                from: rel.from,

                to: rel.to,

                label: rel.type
                    .replaceAll("_", " "),

                arrows: {
                    to: {
                        enabled: true,
                        scaleFactor: 0.7
                    }
                },

                font: {
                    align: "middle"
                }
            }))
        )


        const container = document.getElementById("network")


        const graphData = {
            nodes,
            edges
        }


        const options = {

            autoResize: true,

            layout: {

                hierarchical: {

                    enabled: true,

                    direction: "UD",

                    sortMethod: "directed",

                    levelSeparation: 220,

                    nodeSpacing: 180,

                    treeSpacing: 220
                }
            },

            physics: {
                enabled: false
            },

            nodes: {

                shape: "box",

                margin: 16,

                borderWidth: 2,

                widthConstraint: {
                    minimum: 160,
                    maximum: 220
                },

                shadow: {
                    enabled: true,
                    size: 10
                },

                shapeProperties: {
                    borderRadius: 10
                },

                font: {
                    color: "#ffffff",
                    size: 16
                }
            },

            edges: {

                color: {
                    color: "#94a3b8",
                    highlight: "#e2e8f0"
                },

                width: 2,

                smooth: {
                    enabled: true,
                    type: "cubicBezier",
                    forceDirection: "vertical",
                    roundness: 0.4
                },

                font: {
                    color: "#cbd5e1",
                    size: 10,
                    strokeWidth: 4,
                    strokeColor: "#020617"
                }
            },

            interaction: {

                hover: true,

                tooltipDelay: 100,

                navigationButtons: true,

                keyboard: true
            }
        }


        new vis.Network(
            container,
            graphData,
            options
        )
    })