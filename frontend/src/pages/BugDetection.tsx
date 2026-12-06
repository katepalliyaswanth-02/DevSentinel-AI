import ScannerWorkspace from '../components/ScannerWorkspace'

import { detectBugs } from '../services/api'


const sampleCode = `def calculate():
    return 100 / 0


def add_item(items=[]):
    items.append("New item")
    return items


try:
    result = calculate()
except:
    pass
`


export default function BugDetection() {

  return (

    <ScannerWorkspace

      title="Bug Detection"

      description="Identify programming errors, unsafe patterns and potential runtime failures."

      mode="bug"

      sampleCode={sampleCode}

      scan={detectBugs}

    />

  )

}