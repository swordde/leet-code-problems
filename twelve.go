package main

import "fmt"

func main() {
	nums := [5]int{1, 2, 3, 4, 5}
	target := 3
	start := 1
	k := 0
	for {

		k++
		println(k)
		j := getMinDistance(nums[:], target, start)
		if j == 0 {
			fmt.Println("target not found lol!!!!!!")
		} else {
			print(j)
		}
	}
}

func getMinDistance(nums []int, target int, start int) int {
	n := len(nums)
	for i := range n {
		if nums[i] == target {

			op := i - start
			return op
		}
	}
	return 0
}
