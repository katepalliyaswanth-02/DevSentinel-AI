import ScannerWorkspace from '../components/ScannerWorkspace'

import { scanSecurity } from '../services/api'


const sampleCode = `import hashlib

password = "demo123"
api_key = "example-key"

result = eval("2 + 2")

digest = hashlib.md5(b"demo")

print(digest.hexdigest())
`


export default function SecurityScanner() {

  return (

    <ScannerWorkspace

      title="Security Scanner"

      description="Identify potential security vulnerabilities using Bandit and static source code analysis."

      mode="security"

      sampleCode={sampleCode}

      scan={scanSecurity}

    />

  )

}