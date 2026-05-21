# Ví dụ:

# Home
# Product
# Laptop
# Phone
# iPhone
# Contact

# 👉 In menu theo dạng cây thụt lề.

# 💡 Thực tế: website menu, admin dashboard.


import json
class Solution:
    def renderMenu(self, obj, indent = 0):
        if len(obj["children"]) == 0:
            return obj["name"]     
        s = obj["name"]     
        for item in obj["children"]:
            s += '\n' + (" " * indent) + self.renderMenu(item, indent + 2)
        return s
data = """
{
  "name": "Product",
  "children": [
    {
      "name": "Laptop",
      "children": [
        {
          "name": "Gaming Laptop",
          "children": [
            {
              "name": "ASUS ROG",
              "children": []
            },
            {
              "name": "MSI Titan",
              "children": []
            }
          ]
        },
        {
          "name": "Office Laptop",
          "children": [
            {
              "name": "MacBook Air",
              "children": [
                {
                  "name": "M1",
                  "children": []
                },
                {
                  "name": "M2",
                  "children": []
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Phone",
      "children": [
        {
          "name": "iPhone",
          "children": [
            {
              "name": "iPhone 14",
              "children": []
            },
            {
              "name": "iPhone 15",
              "children": [
                {
                  "name": "Pro",
                  "children": []
                },
                {
                  "name": "Pro Max",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "name": "Android",
          "children": [
            {
              "name": "Samsung",
              "children": [
                {
                  "name": "S Series",
                  "children": [
                    {
                      "name": "S23",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "name": "Xiaomi",
              "children": [
                {
                  "name": "Redmi",
                  "children": []
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Accessories",
      "children": [
        {
          "name": "Headphones",
          "children": [
            {
              "name": "Sony WH-1000XM5",
              "children": []
            }
          ]
        },
        {
          "name": "Chargers",
          "children": [
            {
              "name": "Fast Charger",
              "children": []
            }
          ]
        }
      ]
    }
  ]
}"""
obj = json.loads(data)
s = Solution()
print(s.renderMenu(obj, 0))

